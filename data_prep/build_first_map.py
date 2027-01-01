"""Prepare six unstyled GeoJSON inputs from a local OSM XML map response.

Run with the GDAL/OGR Python bundled with QGIS. Download the source only
once, not once per student. Pass the local .osm file and retrieval date.
Only the selected features and fields, not the raw response, are published.
"""
from datetime import date
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from osgeo import ogr

ROOT = Path(__file__).resolve().parents[1]
BBOX = '-76.620,39.292,-76.610,39.302'
URL = 'https://api.openstreetmap.org/api/0.6/map?bbox=' + BBOX
ROADS = {'motorway', 'trunk', 'primary', 'secondary', 'tertiary',
         'unclassified', 'residential', 'living_street', 'pedestrian', 'service'}

def build(path, retrieved):
    osm = ET.parse(path).getroot()
    bounds = osm.find('bounds')
    assert tuple(float(bounds.get(k)) for k in ('minlon','minlat','maxlon','maxlat')) == tuple(map(float, BBOX.split(',')))
    x0,y0,x1,y1 = map(float, BBOX.split(','))
    frame = ogr.CreateGeometryFromWkt(
        f'POLYGON (({x0} {y0},{x1} {y0},{x1} {y1},{x0} {y1},{x0} {y0}))')
    layers = {name: [] for name in ('streets','buildings','parks','crossings','bus_stops','benches')}
    coords = {}

    def save(layer, obj, key, kind, points):
        geom = ogr.CreateGeometryFromJson(json.dumps({'type':kind, 'coordinates':points}))
        if not geom.IsValid():
            geom = geom.MakeValid()
        clipped = geom.Intersection(frame)
        if clipped is None or clipped.IsEmpty():
            return
        shape = json.loads(clipped.ExportToJson())
        if shape['type'] not in (kind, 'Multi'+kind):
            return
        assert clipped.IsValid()
        # An edge-crossing way can split into several parts. Keep a single
        # geometry type per file so Save Features As creates a valid table.
        if kind != 'Point' and shape['type'] == kind:
            shape = {'type':'Multi'+kind, 'coordinates':[shape['coordinates']]}
        props = {'osm_id':obj.tag+'/'+obj.get('id'), key:tags[key], 'name':tags.get('name')}
        layers[layer].append({'type':'Feature','properties':props,'geometry':shape})

    for obj in osm.findall('node'):
        xy = [float(obj.get('lon')),float(obj.get('lat'))]
        coords[obj.get('id')] = xy
        tags = {t.get('k'):t.get('v') for t in obj.findall('tag')}
        for layer,key,value in [('bus_stops','highway','bus_stop'),('benches','amenity','bench'),
                                ('crossings','highway','crossing')]:
            if tags.get(key) == value:
                save(layer,obj,key,'Point',xy)

    for obj in osm.findall('way'):
        tags = {t.get('k'):t.get('v') for t in obj.findall('tag')}
        points = [coords[n.get('ref')] for n in obj.findall('nd')]
        if tags.get('highway') in ROADS and tags.get('area') != 'yes':
            save('streets',obj,'highway','LineString',points)
        if len(points) >= 4 and points[0] == points[-1]:
            if tags.get('building') not in (None,'no'):
                save('buildings',obj,'building','Polygon',[points])
            if tags.get('leisure') == 'park':
                save('parks',obj,'leisure','Polygon',[points])

    counts = '\n'.join(f'{key}.geojson: {len(rows)}' for key,rows in layers.items())
    assert all(layers.values())
    intro = f"""GES 383 | Activity 2: First-map challenge | Baltimore, Mount Vernon area

Open FIRST_MAP.md in a text editor for the full offline instructions.
Choose exactly three of the six GeoJSON files. Save each as its own
layer in one new GeoPackage. Make a map without a basemap, export a PNG
and exchange it with a reader. Explain one decision and one omission.

Map credit: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright
The six data files are a derivative database under the Open Database
License (ODbL) 1.0: https://opendatacommons.org/licenses/odbl/1-0/
The course materials license does not replace these terms.

Retrieved {retrieved} from:
{URL}

Selection and clipping by GES 383. WGS 84 longitude and latitude
(EPSG:4326), clipped to the request rectangle. The frame is not a legal
boundary. Keep the source ID, selected tag and name where recorded.
No relations or mapper metadata. Omitted records do not prove absence.

Streets: linear ways, not area=yes. Selected highway values:
{', '.join(sorted(ROADS))}.
Buildings: closed ways with building other than no. Parks: closed ways
tagged leisure=park. Polygon repairs as needed. Crossings and bus stops:
nodes tagged highway=crossing or highway=bus_stop. Benches: amenity=bench
nodes. No claim about safety, use, availability or current conditions.

{counts}
"""
    with ZipFile(ROOT/'downloads'/'ges383-first-map.zip','w') as out:
        def add(name, data):
            z = ZipInfo(name, (*date.fromisoformat(retrieved).timetuple()[:3],0,0,0))
            z.external_attr = 0o100644 << 16
            out.writestr(z, data, compress_type=ZIP_DEFLATED)
        add('START.txt',intro)
        add('FIRST_MAP.md',(ROOT/'guides'/'first_map.md').read_bytes())
        for name, rows in layers.items():
            data = {'type':'FeatureCollection','name':name,
                    'attribution':'© OpenStreetMap contributors, https://www.openstreetmap.org/copyright',
                    'license':'https://opendatacommons.org/licenses/odbl/1-0/', 'features':rows}
            add(name+'.geojson',json.dumps(data,ensure_ascii=False,separators=(',',':')))
    print(counts)

if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('Usage: build_first_map.py map.osm YYYY-MM-DD\nDownload once: '+URL)
    build(sys.argv[1], date.fromisoformat(sys.argv[2]).isoformat())
