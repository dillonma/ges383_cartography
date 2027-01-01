GES 383 | Patapsco Valley State Park | Mid-term project

Unzip the folder. Open patapsco_10m.tif first in QGIS 4.4.0. Add crossings.geojson,
then label the name field. The map is a 6 km by 4.5 km study window around
Orange Grove and Avalon, NOT a surveyed park boundary or a trail map.

patapsco_10m.tif: ESA WorldCover 2021 v200. One band. Maryland State Plane
meters, EPSG:26985, 600 columns x 450 rows. Reprojected from the geographic
source by nearest neighbor. These are categorical codes, not magnitudes.

check_50m.tif: same extent and year, 120 columns x 90 rows. Each output
cell takes the most frequent code in its 5 x 5 block of the teaching grid
(GDAL Warp, mode). Use it to check your output or if Warp is unavailable.
NoData = 0 in both files. A valid category disappearing at 50 m is not NoData.

WorldCover codebook (only a subset occurs in this window):
10 Tree cover; 20 Shrubland; 30 Grassland; 40 Cropland; 50 Built-up;
60 Bare / sparse vegetation; 70 Snow and ice; 80 Permanent water bodies;
90 Herbaceous wetland; 95 Mangroves; 100 Moss and lichen.
https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCover_v200

Use this credit on the map:
© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data
(2021) processed by ESA WorldCover consortium. Adapted for GES 383:
Maryland subset, reprojection and aggregation. CC BY 4.0.
Zanaga et al. (2022), ESA WorldCover 10 m 2021 v200.
https://doi.org/10.5281/zenodo.7254221
https://esa-worldcover.org/en/data-access
https://creativecommons.org/licenses/by/4.0/
Source tile:
https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N39W078_Map.tif

river.geojson: Patapsco River reference line, clipped to the study window.
U.S. Census Bureau, 2024 TIGER/Line, Baltimore County Linear Hydrography.
This is a mapped line, not the width, water level or course on a specific day.
https://www2.census.gov/geo/tiger/TIGER2024/LINEARWATER/tl_2024_24005_linearwater.zip

crossings.geojson: two approximate label anchors transcribed from published
coordinates, WGS 84 longitude and latitude, EPSG:4326. These points do not
establish navigable routes, current access, property lines or bridge conditions.
https://en.wikipedia.org/wiki/Patapsco_Swinging_Bridge
https://en.wikipedia.org/wiki/Thomas_Viaduct
Interpretive context and visitor information, Maryland Department of Natural Resources:
https://dnr.maryland.gov/publiclands/Pages/central/PatapscoValley/Avalon/Historic-Sites.aspx
https://dnr.maryland.gov/publiclands/pages/central/patapscovalley/history-patapscovalley.aspx
