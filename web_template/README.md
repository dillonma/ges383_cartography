# Web map starter page

A complete MapLibre map in one file. It has a choropleth, a legend with the city's own shape, and a checkbox that shades everything outside the city.

## Try it

A browser will not load the data if you double-click `index.html`. Start a small web server instead.

1. Open a terminal in this folder.
2. Run `python -m http.server`.
3. Go to `http://localhost:8000`.

For PMTiles in Lab 6, use `npx serve` instead. Python's built-in server cannot send parts of a file.

## Make it yours

1. Copy this folder into your own repository.
2. Replace `tracts.geojson` with your data. Export it from QGIS as GeoJSON in EPSG:4326.
3. In `index.html`, change the numbered sections: the classes, the data files, and the mask.
4. Change the title, the legend heading, and the source note.
5. Turn on GitHub Pages in your repository's settings.

## Files

- `index.html`: the page, with comments
- `tracts.geojson`: tracts in Baltimore City and County, from [`data/`](../data/)
- `city_legal.geojson`: the city's legal boundary
