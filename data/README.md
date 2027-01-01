# Data

[Labs](../labs/README.md) · [Syllabus](../SYLLABUS.md) · [Baltimore demo](#legend_and_mask_demoqgz)

Download the [studio kit](../downloads/ges383-studio.zip) and extract it before opening the projects. Use a working copy, not your only copy. The two GeoPackages intentionally start in different coordinate systems.

## Activity 2: Mount Vernon

The [first-map kit](../downloads/ges383-first-map.zip) includes the [challenge](../guides/first_map.md) and six unstyled GeoJSON files in EPSG:4326. Pick any three. The [OpenStreetMap extract](https://api.openstreetmap.org/api/0.6/map?bbox=-76.620,39.292,-76.610,39.302) covers a rectangle around Mount Vernon, not an official boundary. We selected tags and fields and clipped the features. The extract omits relations, so some complex features are missing. See `START.txt` and the [build script](../data_prep/build_first_map.py) for the exact choices.

Data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). The six data files retain the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/), separate from the course text license.

## `maryland.gpkg`

[Download the Maryland GeoPackage](maryland.gpkg) for [Lab 2](../labs/lab02_choropleths_in_series.md), [Lab 3](../labs/lab03_counting_people_and_things.md) and [Lab 4](../labs/lab04_multivariate_and_cartograms.md). It contains polygons and a table, not a finished map. No Census account or API key is needed. Add both layers from the QGIS Browser.

| Layer | Contents |
|:--|:--|
| `md_tracts` | 1,464 [2024 Maryland tract boundaries](https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_24_tract_500k.zip) at 1:500,000, NAD83 geographic coordinates (EPSG:4269). `GEOID` is text. `NAMELSADCO` names the county or equivalent. |
| `acs_counts` | 1,475 rows from the 2020–2024 American Community Survey five-year estimates. `geoid` is text. No geometry. |

| Counts and published count margins of error | Meaning | Census fields |
|:--|:--|:--|
| `occupied`, `occupied_moe` | Occupied housing units | [B25003](https://api.census.gov/data/2024/acs/acs5/groups/B25003.html), line 001 |
| `rented`, `rented_moe` | Renter-occupied housing units | B25003, line 003 |
| `households`, `households_moe` | Households | [B08201](https://api.census.gov/data/2024/acs/acs5/groups/B08201.html), line 001 |
| `no_vehicle`, `no_vehicle_moe` | Households with no vehicle available | B08201, line 002 |

### Join once and keep the result

1. In `md_tracts` > Properties > Joins, add `acs_counts`. Join field: `geoid`. Target: `GEOID`. Select only the eight count and margin fields, not either ID. Enable a custom prefix and leave it empty for the field names below. Do not use `fid`.
2. Inspect a known tract. Check unique IDs on both sides. To check unmatched rows in both directions, run **Join attributes by field value** with each layer as the input in turn. Inspect the unjoinable output, not just the rows remaining on the map. Do not “fix” a mismatch by replacing nulls with zeros.
3. Export the joined polygons to a new GeoPackage with a projection you can defend. Do not just assign a new CRS. Reopen that layer and check the fields before removing the join.
4. Use Field Calculator to make decimal fields. For renter share use `CASE WHEN "occupied" > 0 THEN 100.0 * "rented" / "occupied" END`. For the no-vehicle share use `CASE WHEN "households" > 0 THEN 100.0 * "no_vehicle" / "households" END`. If a field has a prefix, select its actual name in the calculator.
5. For the region, filter the joined layer with `left("GEOID", 5) IN ('24510','24005')`. For a projected local analysis, EPSG:26985 uses meters. For a public web layer export only permitted fields to GeoJSON in EPSG:4326.

The counts have sampling error. The supplied 90 percent margins are in **units or households**, not percentage points. Do not substitute a numerator's margin for a share's. The two tables describe tract totals separately: they cannot tell you which renter households have no vehicle.

Raw Census Bureau tables: [tenure](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b25003.dat) and [household size by vehicles available](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b08201.dat). These are large national files. The [build script](../data_prep/build_maryland_gpkg.py) keeps Maryland summary level 140 and converts unavailable count codes to null. It retains table rows that have no matching cartographic polygon.

## Patapsco Valley

The [mid-term project](../midterm/README.md) uses a [separate ZIP](../downloads/ges383-patapsco.zip). Unzip it first. The 6 km by 4.5 km rectangle includes both park and neighboring land. It is neither a park boundary nor a measure of public access.

| File | How to read it |
|:--|:--|
| `patapsco_10m.tif` | [ESA WorldCover 2021 v200](https://doi.org/10.5281/zenodo.7254221), a subset resampled by nearest neighbor to EPSG:26985. The cell values are class IDs. Zero means NoData. |
| `check_50m.tif` | The same coverage, aggregated by mode in aligned 5 × 5 blocks. Use it to check your Warp output, not as a second year. |
| `river.geojson` | [Census TIGER/Line 2024 hydrography](https://www2.census.gov/geo/tiger/TIGER2024/LINEARWATER/), Baltimore County, clipped to the frame. A line has no measured channel width. |
| `crossings.geojson` | Two approximate label points in longitude and latitude. The `source` field gives each reference. Use [Maryland DNR](https://dnr.maryland.gov/publiclands/Pages/central/PatapscoValley/Avalon/Historic-Sites.aspx) for historical interpretation. |
| [READ_ME.txt](../midterm/READ_ME.txt) | Class codes, source links and the credit to put on your panel. |

© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium. The derived grids retain [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [ESA’s terms](https://esa-worldcover.org/en/data-access) and the [rebuild script](../data_prep/build_patapsco.py) for the subset, projection and aggregation.

## `baltimore.gpkg`

For Lab 1, Lab 2's second page and the two guides. All layers in this file use Maryland State Plane meters, EPSG:26985.

| Layer | What it is | Source |
|---|---|---|
| `tracts` | 418 census tracts in Baltimore City and Baltimore County, with total and Black or African American alone population | [2024 cartographic boundaries](https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_24_tract_500k.zip); [2020-2024 ACS, table B02001](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b02001.dat) |
| `city_legal` | Baltimore City's legal boundary, harbor included | [Census TIGERweb](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1) |
| `city_shoreline` | Baltimore City, stopping at the shoreline | [2024 cartographic boundaries](https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_county_500k.zip) |
| `county_shoreline` | Baltimore County, stopping at the shoreline | Same as above |
| `neighborhoods` | 279 Neighborhood Statistical Areas, boundaries and names only. These are planning units, not a survey of residents’ identities. | City of Baltimore Department of Planning, [CityView service used here](https://baltegis.baltimorecity.gov/server/rest/services/CityView/Neighborhoods/FeatureServer/0) and [Open Baltimore catalog](https://data.baltimorecity.gov/datasets/baltimore::neighborhood-statistical-area-nsa-boundaries/explore) |

### Fields in `tracts`

| Field | Meaning |
|---|---|
| `geoid` | 11-digit census tract ID |
| `place` | Baltimore City or Baltimore County |
| `pop`, `pop_moe` | Total population and its margin of error |
| `black`, `black_moe` | Black or African American alone, and its margin of error |
| `pct_black`, `pct_black_moe` | Percentage and its margin of error, in percentage points. Blank in two county tracts with no residents |

Margins of error are at the 90 percent confidence level. Some are large. In one city tract the percentage is uncertain by more than 40 points.

## `legend_and_mask_demo.qgz`

A QGIS 4.4 project with two print layouts: the city's shape in the legend, and the city highlighted with an inverted polygon fill. Keep it in the same folder as `baltimore.gpkg`.

## Local alternatives

Extract the [local GIS kit](../downloads/ges383-fallbacks.zip) beside the studio kit. The numbered folders match the [fallback instructions in the six briefs](../labs/README.md#if-a-tool-or-service-fails). The [source and transformation log](FALLBACKS.txt) travels inside the ZIP as `START.txt`. Do not replace working project data without checking units, dates and extent.

- **01 and 06:** Baltimore City [2024 TIGER/Line roads](https://www2.census.gov/geo/tiger/TIGER2024/ROADS/tl_2024_24510_roads.zip) and [area water](https://www2.census.gov/geo/tiger/TIGER2024/AREAWATER/tl_2024_24510_areawater.zip), EPSG:26985. A small vector MBTiles extract of the roads covers central Baltimore at zooms 12–14.
- **02 and 03:** The Maryland inputs in separate files, then an [Open Baltimore building footprint extract](https://data.baltimorecity.gov/maps/buildings-footprint). The latter is for the four tracts named in Lab 3 only. A footprint cannot tell you who lives there.
- **04:** A 20-tract geometry-only [cartogram3](https://plugins.qgis.org/plugins/cartogram3/) run. Join your own fields. Do not use it for distances or for the redlining exercise.
- **Activity 8 only:** `04/holc-baltimore.geojson` contains 60 Baltimore records selected from [Mapping Inequality](https://dsl.richmond.edu/panorama/redlining/data), American Panorama, University of Richmond, [Nelson and team](https://dsl.richmond.edu/panorama/redlining/about). In Single Symbol, set the fill color’s data-defined override to the field `fill`. Duplicate the layer and categorize by `grade` using different colors. These are historical appraisers’ judgments, not measures of residents. Credit the project and identify any changes. These spatial data retain [CC BY-NC 2.5](https://creativecommons.org/licenses/by-nc/2.5/).
- **05:** [USGS 3DEP](https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/13/TIFF/historical/n40w077/USGS_13_n40w077_20250507.tif) cropped and resampled to 10 m in EPSG:26985. This is elevation, not shaded relief or the mid-term land-cover grid.

The [offline web starter](../downloads/ges383-offline-web.zip) is separate. It packages MapLibre GL JS with its license and worker. Still serve the folder locally and supply your own tiles. Keep the [Patapsco project files](../downloads/ges383-patapsco.zip) separate too.

## Terms

Census Bureau data are in the public domain. Baltimore’s [Open Data Portal ordinance, § 9-8(b)](https://codes.baltimorecity.gov/us/md/cities/baltimore/code/1/9-8) permits copying, publication, redistribution, modification and reuse of datasets published through Open Baltimore. Credit the City Department of Planning for the neighborhood layer and cite the service you used. Other services, imagery and tiles may have different terms.

## Rebuild

Run these with the Python that comes with QGIS:

```bash
python data_prep/build_baltimore_gpkg.py
python data_prep/build_demo_project.py
python data_prep/build_maryland_gpkg.py
python data_prep/build_patapsco.py
```

To rebuild the two additional offline ZIPs, use [build_fallbacks.py](../data_prep/build_fallbacks.py) in QGIS 4.4.0 Python with the parent of the cartogram3 4.0.2 plugin directory on `PYTHONPATH`. The first run retrieves data and library files. Review the source notes, extents, license files and feature counts before replacing a teaching release.
