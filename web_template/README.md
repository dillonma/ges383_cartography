# Web map starter page

This [Lab 6](../labs/lab06_tiles_for_the_web.md) starting point is a MapLibre page and two GeoJSON files. The demonstration has a choropleth, a legend with the city's own shape and a checkbox that shades everything outside the city. It loads MapLibre from the internet. It does **not** include a tile basemap.

## Try it

[Open the Baltimore example](index.html) or [download the starter ZIP](../downloads/ges383-web.zip). Unzip the starter before editing it.

A browser will not load the data if you double-click `index.html`. Start a small web server instead.

1. Open a terminal in this folder.
2. Run `python -m http.server 8000 --bind 127.0.0.1` (or substitute `python3` for `python`).
3. Go to `http://localhost:8000`.

For a PMTiles archive, use the plugin's viewer or a server that supports [HTTP range requests](https://docs.protomaps.com/pmtiles/cloud-storage). The raster page works with the local instructions above.

## Offline option

If the campus network or library host is unavailable, use the [offline starter ZIP](../downloads/ges383-offline-web.zip) and the same local server steps. It contains matching local MapLibre scripts, worker, CSS and license. Keep the `lib` folder with the page. Use relative paths for your data and tiles. A local server does not make remote layers available offline.

## Make it yours

1. Copy this folder to your own working folder. For an initial test, use the provided data. Keep an unedited copy.
2. For a polygon map, replace `tracts.geojson` with safe thematic data exported from QGIS in EPSG:4326. Check the property names and numeric types in the first feature. Update the `classes` array, `pct_black` in the paint rule and the popup fields together. Change the no-data label to fit the cause of missing values.
3. Set `bounds` to your area as southwest and northeast longitude/latitude pairs. The example extracts one outer ring from a MultiPolygon. For another place, don't leave the Baltimore outline or checkbox on the page. Either adapt them to a valid single outline or remove the city and mask sources, layers, controls and patch generation together. Keep the data-class legend. Ask in studio about multipart boundaries or non-polygon symbols.
4. Change the browser title, heading, legend, source, credits, summary and interaction. Do not include fields you would not put in a popup: readers can download the whole file.

## Add your XYZ basemap

Export the Lab 5 base **without the thematic layer**. Use XYZ numbering, 256-pixel PNG tiles and a `tiles` folder next to `index.html`. Keep the numbered subfolders intact. For another file type, change the extension. The example below assumes zooms 10 to 12. Substitute your actual minimum and maximum.

Inside `map.on('load', () => {`, before the first `map.addSource('tracts', ...)`, add the following. Replace the sample attribution with the credits your sources require.

```js
const tileRoot = new URL('./tiles/', document.baseURI).href;
map.addSource('base', {
  type: 'raster',
  tiles: [tileRoot + '{z}/{x}/{y}.png'],
  tileSize: 256, minzoom: 10, maxzoom: 12,
  attribution: '© OpenStreetMap contributors'
});
map.addLayer({ id: 'base', type: 'raster', source: 'base' });
```

Set the initial view inside the exported area at a zoom you generated. A solid polygon fill can obscure a perfectly good base. In the thematic layer's `paint` object, try `'fill-opacity': 0.8,` before `'fill-color'`, then check the effect on the colors against your legend. A better answer may be a thinner context layer or a switch to hide the theme.

If the base is blank, open one actual PNG from your folder in the browser using the local server. Check the path, extension, zoom, extent and XYZ versus TMS numbering. Compare a known place and value with QGIS. See [MapLibre's raster example](https://maplibre.org/maplibre-gl-js/docs/examples/add-a-raster-tile-source/) and [OpenStreetMap's credit requirements](https://www.openstreetmap.org/copyright).

## Turn it in

For private work, ZIP the site contents including the tiles, data, page and a short launch note. Extract and test a copy in a new location. Note any internet dependencies. If you choose public sharing, check permissions and remove sensitive attributes **before** pushing anything, then enable GitHub Pages and submit the page URL rather than the code view. Both routes have the same rubric.

## Files

- `index.html`: the page, with comments
- `tracts.geojson`: tracts in Baltimore City and County, from [`data/`](../data/)
- `city_legal.geojson`: the city's legal boundary
