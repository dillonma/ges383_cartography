# Lab 6: Tiles for the web

**Assigned** Mon Apr 19. **Part A check-in** Wed Apr 28. **Due** Mon May 3.

Turn your Lab 5 basemap into tiles and publish an interactive map.

## Part A: Raster tiles

1. In your Lab 5 project, set which layers appear at which scales.
2. Run Generate XYZ tiles (Directory) for a small area. Start with zoom levels 10 to 14.
3. Count the files and check the folder size before you add another zoom level. Each level has about four times as many tiles as the one before.
4. Copy the [web template](../web_template/) and add your tiles beneath the data.

## Part B: Vector tiles

1. Export the same area with QGIS2VectorTiles.
2. Save the result as a single PMTiles file and load it in your page with a MapLibre style.
3. Publish the page on GitHub Pages.
4. If the PMTiles file does not load on GitHub Pages, publish the raster version and describe what happened. You will not lose points for this.

## Turn in

- A working link
- A PDF or screenshot of the map at three zoom levels
- A map memo

## Question for the memo

List every company, agency, and volunteer project your page depends on. What would stop working if one of them left, and who did the work you did not pay for?
