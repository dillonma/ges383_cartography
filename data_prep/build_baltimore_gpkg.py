"""Build data/baltimore.gpkg, the small dataset the course shares.

Run it with the Python that ships with QGIS (it uses only PyQGIS and the
standard library):

    python data_prep/build_baltimore_gpkg.py

Layers, all in Maryland State Plane meters (EPSG:26985):
    tracts           2024 tracts, Baltimore City and Baltimore County,
                     with 2020-2024 ACS table B02001
    city_legal       Baltimore City legal boundary, harbor included
    city_shoreline   Baltimore City clipped to the shoreline
    county_shoreline Baltimore County clipped to the shoreline
    neighborhoods    Baltimore City Neighborhood Statistical Areas (names only)

Also writes tracts.geojson and city_legal.geojson to web_template/.
"""
import math
import os
import sys
import tempfile
import urllib.request
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from qgis.core import (
    QgsApplication, QgsCoordinateReferenceSystem, QgsCoordinateTransform,
    QgsFeature, QgsFeatureRequest, QgsGeometry, QgsProject,
    QgsVectorFileWriter, QgsVectorLayer,
)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "baltimore.gpkg"
RAW = Path(os.environ.get("GES383_RAW", Path(tempfile.gettempdir()) / "ges383_raw"))
RAW.mkdir(parents=True, exist_ok=True)

SOURCES = {
    "acsdt5y2024-b02001.dat": "https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b02001.dat",
    "cb_2024_24_tract_500k.zip": "https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_24_tract_500k.zip",
    "cb_2024_us_county_500k.zip": "https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_county_500k.zip",
    "city_legal.geojson": "https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1/query?where=GEOID%3D%2724510%27&outFields=GEOID,NAME&returnGeometry=true&outSR=4326&f=geojson",
    "neighborhoods.geojson": "https://baltegis.baltimorecity.gov/server/rest/services/CityView/Neighborhoods/FeatureServer/0/query?where=1%3D1&outFields=Name&returnGeometry=true&outSR=4326&f=geojson",
}
for name, url in SOURCES.items():
    if not (RAW / name).exists():
        print("downloading", name)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        (RAW / name).write_bytes(urllib.request.urlopen(req, timeout=300).read())

app = QgsApplication([], False)
app.initQgis()
CRS = QgsCoordinateReferenceSystem("EPSG:26985")


def open_layer(path):
    layer = QgsVectorLayer(str(path), "src", "ogr")
    assert layer.isValid(), path
    return layer


def build(name, fields, rows):
    """rows: iterable of (geometry, source crs, attributes)."""
    layer = QgsVectorLayer(f"MultiPolygon?crs=EPSG:26985&{fields}", name, "memory")
    feats = []
    for geom, crs, attrs in rows:
        g = QgsGeometry(geom)
        g.transform(QgsCoordinateTransform(crs, CRS, QgsProject.instance()))
        g.convertToMultiType()
        f = QgsFeature(layer.fields())
        f.setGeometry(g)
        f.setAttributes(attrs)
        feats.append(f)
    layer.dataProvider().addFeatures(feats)
    opts = QgsVectorFileWriter.SaveVectorOptions()
    opts.driverName, opts.layerName = "GPKG", name
    opts.actionOnExistingFile = (
        QgsVectorFileWriter.ActionOnExistingFile.CreateOrOverwriteLayer
        if OUT.exists() else QgsVectorFileWriter.ActionOnExistingFile.CreateOrOverwriteFile)
    err = QgsVectorFileWriter.writeAsVectorFormatV3(
        layer, str(OUT), QgsProject.instance().transformContext(), opts)
    assert err[0] == QgsVectorFileWriter.WriterError.NoError, err
    print(f"{name}: {len(feats)} features")


# ACS table B02001: total population and Black or African American alone
acs = {}
with open(RAW / "acsdt5y2024-b02001.dat") as fh:
    head = fh.readline().strip().split("|")
    want = [head.index(c) for c in ("B02001_E001", "B02001_M001", "B02001_E003", "B02001_M003")]
    for line in fh:
        if line.startswith(("1400000US24510", "1400000US24005")):
            p = line.strip().split("|")
            acs[p[0][9:]] = [int(p[i]) for i in want]


def tract_rows():
    src = open_layer(f"/vsizip/{RAW}/cb_2024_24_tract_500k.zip")
    for f in src.getFeatures(QgsFeatureRequest().setFilterExpression("COUNTYFP in ('005','510')")):
        pop, pop_m, blk, blk_m = acs[f["GEOID"]]
        pct = pct_m = None
        if pop > 0:
            p = blk / pop
            # Census Bureau formula for the margin of error of a proportion
            inside = blk_m ** 2 - (p * pop_m) ** 2
            if inside < 0:
                inside = blk_m ** 2 + (p * pop_m) ** 2
            pct, pct_m = round(100 * p, 1), round(100 * math.sqrt(inside) / pop, 1)
        place = "Baltimore City" if f["COUNTYFP"] == "510" else "Baltimore County"
        yield f.geometry(), src.crs(), [f["GEOID"], place, pop, pop_m, blk, blk_m, pct, pct_m]


def simple_rows(path, expr, attrs):
    src = open_layer(path)
    req = QgsFeatureRequest()
    if expr:
        req.setFilterExpression(expr)
    for f in src.getFeatures(req):
        yield f.geometry(), src.crs(), attrs(f)


OUT.unlink(missing_ok=True)
build("tracts",
      "field=geoid:string(11)&field=place:string(20)&field=pop:integer&field=pop_moe:integer"
      "&field=black:integer&field=black_moe:integer&field=pct_black:double&field=pct_black_moe:double",
      tract_rows())
counties = f"/vsizip/{RAW}/cb_2024_us_county_500k.zip"
one = "field=name:string(40)"
build("city_legal", one, simple_rows(RAW / "city_legal.geojson", None, lambda f: ["Baltimore City"]))
build("city_shoreline", one, simple_rows(counties, "GEOID='24510'", lambda f: ["Baltimore City"]))
build("county_shoreline", one, simple_rows(counties, "GEOID='24005'", lambda f: ["Baltimore County"]))
build("neighborhoods", one, simple_rows(RAW / "neighborhoods.geojson", None, lambda f: [f["Name"]]))


def export_web(table, fields):
    """Longitude/latitude GeoJSON copies for web_template/."""
    layer = QgsVectorLayer(f"{OUT}|layername={table}", table, "ogr")
    opts = QgsVectorFileWriter.SaveVectorOptions()
    opts.driverName = "GeoJSON"
    opts.ct = QgsCoordinateTransform(CRS, QgsCoordinateReferenceSystem("EPSG:4326"), QgsProject.instance())
    opts.attributes = [layer.fields().indexOf(f) for f in fields]
    opts.layerOptions = ["RFC7946=YES", "COORDINATE_PRECISION=5"]
    out = ROOT / "web_template" / f"{table}.geojson"
    err = QgsVectorFileWriter.writeAsVectorFormatV3(layer, str(out), QgsProject.instance().transformContext(), opts)
    assert err[0] == QgsVectorFileWriter.WriterError.NoError, err


export_web("tracts", ["geoid", "place", "pct_black", "pct_black_moe"])
export_web("city_legal", ["name"])
print("wrote", OUT, f"{OUT.stat().st_size / 1e6:.1f} MB")
sys.stdout.flush()
os._exit(0)
