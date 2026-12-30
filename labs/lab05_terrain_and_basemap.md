# Lab 5: Terrain and basemap

**Assigned** Mon Apr 12. **Draft** Wed Apr 21. **Due** Mon Apr 26.

Design a basemap with terrain that sits quietly beneath thematic data. You will turn it into web tiles in Lab 6.

## Data

- Elevation from the [USGS 3D Elevation Program](https://www.usgs.gov/faqs/what-types-elevation-datasets-are-available-what-formats-do-they-come-and-where-can-i-download), loaded as a Cloud Optimized GeoTIFF
- Water, roads, parks, and places from OpenStreetMap

## Steps

1. Load only the part of the elevation file you need, and reproject it.
2. Make three hillshades with light from 315°, 337.5°, and 45°. Compare them on the same valley.
3. Add contours and a restrained color tint. Blend them with the hillshade.
4. Add generalized water, roads, and place labels. Remove whatever your final project does not need.
5. Test the basemap by placing one of your earlier thematic layers on top.

## Turn in

- The basemap alone, and the basemap under a thematic layer, as PDFs
- Your terrain specification sheet
- A map memo

## Question for the memo

Which light direction did you choose, and did any valleys read as ridges? What did you leave off the basemap, and who would notice?
