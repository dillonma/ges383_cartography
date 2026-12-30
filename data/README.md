# Data

Small Baltimore files for the labs and guides. All layers use Maryland State Plane meters, EPSG:26985.

## `baltimore.gpkg`

| Layer | What it is | Source |
|---|---|---|
| `tracts` | 418 census tracts in Baltimore City and Baltimore County, with total and Black or African American alone population | [2024 cartographic boundaries](https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_24_tract_500k.zip); [2020-2024 ACS, table B02001](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b02001.dat) |
| `city_legal` | Baltimore City's legal boundary, harbor included | [Census TIGERweb](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1) |
| `city_shoreline` | Baltimore City, stopping at the shoreline | [2024 cartographic boundaries](https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_county_500k.zip) |
| `county_shoreline` | Baltimore County, stopping at the shoreline | Same as above |
| `neighborhoods` | 279 Neighborhood Statistical Areas, names only | [City of Baltimore](https://data.baltimorecity.gov/datasets/baltimore::neighborhood-statistical-area-nsa-boundaries/explore) |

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

## Terms

Census Bureau data are in the public domain. The city's page for the neighborhood boundaries did not state a license when these files were made, so confirm the terms before you republish that layer.

## Rebuild

Run these with the Python that comes with QGIS:

```bash
python data_prep/build_baltimore_gpkg.py
python data_prep/build_demo_project.py
```
