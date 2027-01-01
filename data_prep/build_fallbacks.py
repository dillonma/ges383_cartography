"""Rebuild the student-only offline packs with QGIS 4.4 Python.

Use cartogram3 4.0.2 from the QGIS plugin directory on PYTHONPATH.
Optional first argument: a local cache of inputs to reuse between builds.
The standalone archives, not this script, are the students' starting point.
"""
import csv
import json
import os
from pathlib import Path
import sys
import tempfile
from urllib.request import urlretrieve
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
from osgeo import gdal, ogr
from qgis.core import (QgsApplication,QgsProject,QgsVectorLayer,QgsFeature,QgsGeometry,
    QgsCoordinateReferenceSystem,QgsCoordinateTransform,QgsProcessingFeedback,
    QgsVectorFileWriter,QgsVectorTileWriter,QgsRectangle)

root=Path(__file__).resolve().parents[1]
work=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'scratch'/'fallbacks'
city='https://services1.arcgis.com/UWYHeuuJISiGmgXx/arcgis/rest/services/buildings/FeatureServer/0/query'
query='?geometry=-76.632,39.284,-76.602,39.312&geometryType=esriGeometryEnvelope&inSR=4326&spatialRel=esriSpatialRelIntersects&where=1%3D1&outFields=OBJECTID_1&outSR=4326&returnGeometry=true&f=geojson&orderByFields=OBJECTID_1&resultRecordCount=1500&resultOffset='
dem='https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/13/TIFF/historical/n40w077/USGS_13_n40w077_20250507.tif'
cdn='https://unpkg.com/maplibre-gl@6.23.1/'

def get(name,url):
    path=work/name
    if not path.exists():
        urlretrieve(url,path)
    return path

def pack(file,items):
    path=root/'downloads'/file
    with ZipFile(path,'w') as z:
        for name,source in items.items():
            info=ZipInfo(name,(2027,1,1,0,0,0))
            info.external_attr=0o100644<<16
            z.writestr(info,source.read_bytes() if isinstance(source,Path) else source.encode(),
                       compress_type=ZIP_DEFLATED)
    with ZipFile(path) as z:
        assert z.testzip() is None
    print(file,path.stat().st_size)

def cartogram(path):
    from cartogram3.lib.cartogramfeatures import CartogramFeatures
    src=str(root/'data/maryland.gpkg')+'|layername='
    totals={f['geoid']:f['households'] for f in QgsVectorLayer(src+'acs_counts','counts','ogr').getFeatures()}
    layer=QgsVectorLayer(src+'md_tracts','tracts','ogr')
    m=QgsVectorLayer('MultiPolygon?crs=EPSG:26985&field=GEOID:string&field=weight:integer','test','memory')
    tr=QgsCoordinateTransform(layer.crs(),m.crs(),QgsProject.instance())
    items=[]
    for f in layer.getFeatures():
        key=f['GEOID']
        if not key.startswith('24510') or not totals[key]:continue
        g=f.geometry()
        pt=g.centroid().asPoint()
        if not (-76.635<pt.x()<-76.602 and 39.282<pt.y()<39.314):continue
        g.transform(tr)
        test=QgsFeature(m.fields())
        test.setGeometry(g.densifyByDistance(45))
        test.setAttributes([key,totals[key]])
        items.append(test)
    assert len(items)==20 and m.dataProvider().addFeatures(items)[0]
    m.updateExtents()
    fback=QgsProcessingFeedback()
    algo=CartogramFeatures.from_polygon_layer(m,'weight',fback)
    print('cartogram iterations, average ratio:',algo.transform(25,1.10))
    del algo
    out=QgsVectorLayer('MultiPolygon?crs=EPSG:26985&field=GEOID:string','warped','memory')
    for f in m.getFeatures():
        g=f.geometry().buffer(0,4)
        assert g.area()>0 and g.isGeosValid()
        g.convertToMultiType()
        a=QgsFeature(out.fields())
        a.setGeometry(g)
        a.setAttributes([f['GEOID']])
        assert out.dataProvider().addFeature(a)
    opts=QgsVectorFileWriter.SaveVectorOptions()
    opts.driverName='GPKG'
    opts.layerName='warped_households'
    assert QgsVectorFileWriter.writeAsVectorFormatV3(out,str(path),QgsProject.instance().transformContext(),opts)[0]==0

def make(folder):
    gdal.UseExceptions()
    ogr.UseExceptions()
    items={'START.txt':root/'data/FALLBACKS.txt'}
    for name,kind in [('roads','roads'),('water','areawater')]:
        source=get(name+'.zip',f'https://www2.census.gov/geo/tiger/TIGER2024/{kind.upper()}/tl_2024_24510_{kind}.zip')
        file=folder/(name+'.gpkg')
        gdal.VectorTranslate(str(file),'/vsizip/'+source.as_posix(),format='GPKG',layerName=name,
                             dstSRS='EPSG:26985',selectFields=['FULLNAME','MTFCC'])
        items['01/'+file.name]=file
    md=root/'data/maryland.gpkg'
    fgb=folder/'md_tracts.fgb'
    gdal.VectorTranslate(str(fgb),str(md),format='FlatGeobuf',layers=['md_tracts'])
    items['02/'+fgb.name]=fgb
    src=ogr.Open(str(md))
    layer=src.GetLayerByName('acs_counts')
    fields=[f.GetName() for f in layer.schema]
    tab=folder/'acs_counts.csv'
    with tab.open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(fields)
        writer.writerows([r[k] for k in fields] for r in layer)
    items['02/'+tab.name]=tab
    items['02/acs_counts.csvt']=','.join(['"String"']+['"Integer"']*(len(fields)-1))+'\n'
    features={}
    for i in range(0,50000,1500):
        records=json.loads(get('build'+str(i)+'.geojson',city+query+str(i)).read_text())['features']
        for f in records:
            key=f['properties']['OBJECTID_1']
            assert key not in features
            f['properties']={'foot_id':key}
            features[key]=f
        if len(records)<1500:break
    assert len(features)>2000
    print('footprint records',len(features))
    fc=folder/'buildings.geojson'
    fc.write_text(json.dumps(dict(type='FeatureCollection',features=list(features.values()))))
    bld=folder/'footprints.gpkg'
    gdal.VectorTranslate(str(bld),str(fc),format='GPKG',layerName='footprints',dstSRS='EPSG:26985',
                         geometryType='PROMOTE_TO_MULTI',makeValid=True)
    items['03/'+bld.name]=bld
    warped=folder/'warped.gpkg'
    cartogram(warped)
    items['04/'+warped.name]=warped
    archive=get('mappinginequality.json','https://dsl.richmond.edu/panorama/redlining/static/mappinginequality.json')
    areas=[f for f in json.loads(archive.read_text())['features']
           if f['properties']['city']=='Baltimore' and f['properties']['state']=='MD']
    assert len(areas)==60 and all('fill' in f['properties'] for f in areas)
    items['04/holc-baltimore.geojson']=json.dumps(dict(type='FeatureCollection',features=areas))
    height=work/'dem383.tif'
    if not height.exists():
        gdal.Warp(str(height),'/vsicurl/'+dem,dstSRS='EPSG:26985',xRes=10,yRes=10,
            outputBounds=(-76.66,39.28,-76.594,39.34),outputBoundsSRS='EPSG:4326',
            resampleAlg='bilinear',creationOptions=['COMPRESS=DEFLATE'])
    items['05/baltimore-10m.tif']=height
    roads=QgsVectorLayer(str(folder/'roads.gpkg'),'roads','ogr')
    proj=QgsCoordinateTransform(QgsCoordinateReferenceSystem('EPSG:4326'),
                                QgsCoordinateReferenceSystem('EPSG:3857'),QgsProject.instance())
    mb=folder/'roads.mbtiles'
    w=QgsVectorTileWriter()
    w.setDestinationUri('type=mbtiles&url='+str(mb))
    w.setLayers([QgsVectorTileWriter.Layer(roads)])
    w.setExtent(proj.transformBoundingBox(QgsRectangle(-76.632,39.284,-76.602,39.312)))
    w.setMinZoom(12)
    w.setMaxZoom(14)
    assert w.writeTiles()
    del w
    items['06/'+mb.name]=mb
    pack('ges383-fallbacks.zip',items)
    html=(root/'web_template/index.html').read_text().replace(cdn+'dist/','./lib/')
    assert 'unpkg.com' not in html
    web={'index.html':html,'START.txt':root/'web_template/OFFLINE.txt','LICENSE':root/'LICENSE'}
    for n in ('tracts.geojson','city_legal.geojson'):web[n]=root/'web_template'/n
    for n in ('maplibre-gl.css','maplibre-gl.mjs','maplibre-gl-worker.mjs'):
        web['lib/'+n]=get(n,cdn+'dist/'+n)
    web['lib/LICENSE.txt']=get('LICENSE.txt',cdn+'LICENSE.txt')
    pack('ges383-offline-web.zip',web)

if __name__=='__main__':
    work.mkdir(parents=True,exist_ok=True)
    app=QgsApplication([],False)
    app.initQgis()
    with tempfile.TemporaryDirectory() as folder:make(Path(folder))
    app.exitQgis()
