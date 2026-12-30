# The city's shape in the legend

Make the legend symbol for "Baltimore City" look like Baltimore City. Everything else in the legend keeps its ordinary rectangle.

![Choropleth of Baltimore City and County with the city's outline in the legend](img/legend_city_outline.png)

The model is Figure 1 in [The Ground Rent Machine](https://www.tandfonline.com/doi/full/10.1080/24694452.2024.2353172) (Jurjevich and Mahmoudi 2024). To see a finished version, open [`data/legend_and_mask_demo.qgz`](../data/) and then Project > Layouts > 1 Outline only.

## Shortcut: import the finished shape

1. Open Settings > Style Manager.
2. Choose Import / Export > Import Item(s) and select [`styles/ge383_styles.xml`](../styles/ge383_styles.xml).
3. Select all and import.
4. Go to "Use the shape" below.

Do this once to see how it works. For Lab 1, make your own.

## Make the shape from a boundary file

1. **Reproject the boundary.** Run Processing Toolbox > Reproject layer on the city boundary. Set the target to EPSG:26985, Maryland State Plane in meters.
2. **Simplify it.** Run Simplify on the result with a tolerance of 100 meters. A legend symbol is less than a centimeter wide and cannot show more detail.
3. **Copy it.** Select the city, then choose Edit > Copy Features.
4. **Paste it into a text editor.** You will see a header row, then the geometry, then the attributes. Keep only the geometry: everything from `Polygon` or `MultiPolygon` through the last closing parenthesis. This format is called WKT, for well-known text.
5. **Save it as a shape.** In the Style Manager, open the Legend Patch Shapes tab, click Add, and choose Fill Legend Patch Shape. Paste the text, leave "Preserve aspect ratio" checked, and save it with a clear name.

If the clipboard has no geometry, go to Settings > Options > Data Sources and set "Copy features as" to "Plain text, WKT geometry."

## Use the shape

1. In the print layout, select the legend. Set its synchronization mode to Manual so that you can edit items.
2. Double-click the "Baltimore City" entry.
3. Under Patch, choose your shape. Set the width to match the other symbols, 7 mm by default, and the height to about 7 mm.
4. The symbol keeps the layer's own style. For an outline, give the layer a transparent fill and a dark stroke.

## If something looks wrong

| Problem | Likely cause |
|---|---|
| The city is too wide | You copied longitude and latitude. Reproject first |
| The symbol is a solid blob | The shape has too many points, or the stroke is too thick for its size |
| QGIS rejects the text | The header or attributes are still attached, or the text is a GeometryCollection |
| The shape does not appear | The legend is still synchronized. Switch it to Manual |

## Think about it

- Which boundary did you use? The [data folder](../data/README.md) has two versions of the city: one includes the harbor and one stops at the shoreline.
- Who drew that line, and when? What would the legend look like if residents had drawn it?
