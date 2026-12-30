"""Build the two unjoined layers for Labs 2 to 4 using QGIS's GDAL bindings.

Run with the Python distributed with QGIS. Original national ACS tables and
the Maryland boundary ZIP are cached outside the course repository.
"""
import csv
import os
import shutil
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

from osgeo import gdal, ogr

gdal.UseExceptions()
ogr.UseExceptions()
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "maryland.gpkg"
RAW = Path(os.environ.get("GES383_RAW", Path(tempfile.gettempdir()) / "ges383_raw"))
RAW.mkdir(exist_ok=True, parents=True)
BASE = "https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/"
BOUNDARY = "https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_24_tract_500k.zip"


def cache(url):
    path = RAW / url.rsplit("/", 1)[1]
    if not path.exists():
        tmp = path.with_suffix(".part")
        with urlopen(Request(url, headers={"User-Agent": "GES383/1.0"}), timeout=300) as src:
            with tmp.open("wb") as dst:
                shutil.copyfileobj(src, dst)
        tmp.replace(path)
    return path


def read_md(path, table, index):
    """Keep the total and one component, with published count MOEs."""
    rows = {}
    cols = [f"{table}_{kind}{n:03}" for n in (1, index) for kind in ("E", "M")]
    with path.open(encoding="utf-8-sig", newline="") as src:
        head = next(src).strip().split("|")
        positions = [head.index(col) for col in cols]
        for line in src:
            if not line.startswith("1400000US24"):
                continue
            fields = next(csv.reader([line], delimiter="|"))
            key = fields[0][9:]
            if len(key) != 11 or key in rows:
                raise ValueError(f"Check tract ID {key} in {table}")
            # No valid negative counts or count MOEs in either table.
            rows[key] = [int(fields[i]) if fields[i].isdigit() else None for i in positions]
    return rows


def build():
    urls = [BOUNDARY, BASE + "acsdt5y2024-b25003.dat", BASE + "acsdt5y2024-b08201.dat"]
    with ThreadPoolExecutor(max_workers=3) as pool:
        bounds, tenure, vehicles = pool.map(cache, urls)
    a = read_md(tenure, "B25003", 3)
    b = read_md(vehicles, "B08201", 2)
    if not a or a.keys() != b.keys():
        raise ValueError("ACS tracts differ between tables")
    names = ("occupied", "occupied_moe", "rented", "rented_moe",
             "households", "households_moe", "no_vehicle", "no_vehicle_moe")
    with tempfile.TemporaryDirectory(dir=OUT.parent) as tmp:
        target = Path(tmp) / OUT.name
        # Keep geographic coordinates: choosing a map projection is part of Lab 2.
        db = gdal.VectorTranslate(
            str(target), "/vsizip/" + bounds.resolve().as_posix(), format="GPKG",
            layerName="md_tracts", selectFields=["GEOID", "NAMELSADCO", "NAMELSAD"],
            geometryType="PROMOTE_TO_MULTI")
        spatial = db.GetLayerByName("md_tracts")
        ids = {f["GEOID"] for f in spatial}
        if len(ids) != spatial.GetFeatureCount() or ids - a.keys():
            raise ValueError("Duplicate geometry or tract without ACS row")
        table = db.CreateLayer("acs_counts", geom_type=ogr.wkbNone)
        table.CreateField(ogr.FieldDefn("geoid", ogr.OFTString))
        for name in names:
            table.CreateField(ogr.FieldDefn(name, ogr.OFTInteger))
        table.StartTransaction()
        for key in sorted(a):
            row = ogr.Feature(table.GetLayerDefn())
            row["geoid"] = key
            for name, value in zip(names, a[key] + b[key]):
                if value is not None:
                    row[name] = value
            table.CreateFeature(row)
        table.CommitTransaction()
        row = table = spatial = db = None
        target.replace(OUT)
    print(f"{len(ids)} geometries, {len(a)} ACS rows; table only: {sorted(a.keys()-ids)}")


if __name__ == "__main__":
    build()
