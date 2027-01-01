"""Make the unstyled two-resolution classroom extract using the GDAL bundled with QGIS.

Run with QGIS Python. The /vsicurl/ reader requests only part of one WorldCover tile.
Alternatively set WORLD_COVER_TILE to a local copy of the same GeoTIFF.
"""
import os
import json
import urllib.request
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from osgeo import gdal, ogr, osr

for module in (gdal,ogr,osr):
    module.UseExceptions()
ROOT=Path(__file__).resolve().parents[1]
TILE='https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N39W078_Map.tif'
BOX=(420000,171500,426000,176000)
HYDRO='https://www2.census.gov/geo/tiger/TIGER2024/LINEARWATER/tl_2024_24005_linearwater.zip'
NAMES=['patapsco_10m.tif','check_50m.tif','crossings.geojson','READ_ME.txt','river.geojson']

def river(folder):
    zipfile=folder/'water.zip'
    urllib.request.urlretrieve(HYDRO,zipfile)
    d=ogr.Open('/vsizip/'+zipfile.as_posix())
    lyr=d.GetLayer(0)
    lyr.SetAttributeFilter("FULLNAME = 'Patapsco Riv'")
    source=lyr.GetSpatialRef().Clone()
    md=osr.SpatialReference()
    md.ImportFromEPSG(26985)
    ll=osr.SpatialReference()
    ll.ImportFromEPSG(4326)
    for s in (source,md,ll):s.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    project=osr.CoordinateTransformation(source,md)
    to_web=osr.CoordinateTransformation(md,ll)
    x,y,X,Y=BOX
    clip=ogr.CreateGeometryFromWkt(f'POLYGON(({x} {y},{x} {Y},{X} {Y},{X} {y},{x} {y}))')
    features=[]
    for f in lyr:
        g=f.GetGeometryRef().Clone()
        g.Transform(project)
        part=g.Intersection(clip)
        if part.IsEmpty():continue
        part.Transform(to_web)
        features.append(dict(type='Feature',geometry=json.loads(part.ExportToJson()),
            properties=dict(name='Patapsco River',source='US Census Bureau TIGER/Line 2024')))
    assert features
    (folder/'river.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=features))+'\n')

def generate(folder):
    src=os.environ.get('WORLD_COVER_TILE','/vsicurl/'+TILE)
    for name,step,method in [(NAMES[0],10,'near'),(NAMES[1],50,'mode')]:
        path=str(folder/name)
        ds=gdal.Warp(path,src,format='GTiff',dstSRS='EPSG:26985',outputBounds=BOX,
                     xRes=step,yRes=step,resampleAlg=method,overviewLevel='NONE',
                     srcNodata=0,dstNodata=0,outputType=gdal.GDT_Byte,
                     creationOptions=['COMPRESS=DEFLATE','TILED=YES'])
        band=ds.GetRasterBand(1)
        band.SetColorTable(None)
        band.SetColorInterpretation(gdal.GCI_GrayIndex)
        band.SetDescription('WorldCover 2021 v200 | category code')
        ds.SetMetadataItem('TIFFTAG_COPYRIGHT','ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium. CC BY 4.0')
        assert (ds.RasterXSize,ds.RasterYSize)==(6000//step,4500//step)
        print(name,sorted(set(band.ReadRaster())))
        band=None
        ds=None
        src=path
    river(folder)
    features=[]
    for name,lon,lat,source in [
        ('Swinging Bridge',-76.74968,39.241159,'https://en.wikipedia.org/wiki/Patapsco_Swinging_Bridge'),
        ('Thomas Viaduct',-76.71333,39.22167,'https://en.wikipedia.org/wiki/Thomas_Viaduct')]:
        features.append(dict(type='Feature',geometry=dict(type='Point',coordinates=[lon,lat]),
            properties=dict(name=name,source=source,precision='Approximate interpretive anchor only')))
    (folder/NAMES[2]).write_text(json.dumps(dict(type='FeatureCollection',features=features),indent=2)+'\n')
    (folder/NAMES[3]).write_bytes((ROOT/'midterm/READ_ME.txt').read_bytes())
    path=ROOT/'downloads/ges383-patapsco.zip'
    path.parent.mkdir(exist_ok=True)
    with ZipFile(path,'w') as z:
        for name in NAMES:
            info=ZipInfo(name,(2027,1,1,0,0,0))
            info.external_attr=0o100644<<16
            z.writestr(info,(folder/name).read_bytes(),compress_type=ZIP_DEFLATED)
    print(path,path.stat().st_size)

if __name__=='__main__':
    with TemporaryDirectory() as t:generate(Path(t))
