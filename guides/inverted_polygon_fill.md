# Highlighting a place with an inverted polygon fill

Shade everything outside a polygon so that the polygon stands out.

![The same map with everything outside Baltimore City shaded gray](img/inverted_polygon_mask.png)

To see a finished version, open [`data/legend_and_mask_demo.qgz`](../data/) and then Project > Layouts > 2 City highlighted.

## Steps

1. **Add the boundary twice.** One copy is the outline and appears in the legend. The other is the mask. Name them clearly.
2. **Order the layers.** Put the outline on top, then the mask, then the data.
3. **Style the mask.** Open its Symbology and change Single Symbol to Inverted Polygons. Select the fill, choose a gray, set the opacity to about 45 percent, and set the stroke to No Pen.
4. **Style the outline.** Use a transparent fill and a dark stroke.
5. **Clean up the legend.** Remove the mask from the legend. Give the outline [the city's shape](city_in_the_legend.md).

[`styles/ge383_styles.xml`](../styles/ge383_styles.xml) has two mask fills to start from. "Mask, shade" is a translucent gray. "Mask, fade" is a translucent white that washes out the surroundings.

## Highlight one neighborhood

The mask shades whatever is outside the features in its layer. If the layer holds all 279 neighborhoods, only the area outside the city is shaded.

1. Add the `neighborhoods` layer.
2. Right-click it, choose Filter, and enter `"name" = 'Upton'`.
3. Style it as an inverted polygon mask.

To make a series with one map per neighborhood, turn on Atlas in the layout and use neighborhoods as the coverage layer. Then set the mask's sub renderer to Rule-based, with one rule: `$id = @atlas_featureid`.

## What the mask does to your map

**It changes the colors.** The gray mixes with everything beneath it, so tracts under the mask no longer match the legend. Either say so on the map or stop asking readers to compare the two areas.

**It makes an argument.** In the 2020 to 2024 American Community Survey, 43 percent of the Black residents of Baltimore City and County live in the county. The mask turns them into background. It also cuts the band of majority-Black tracts that crosses the city's northwest line.

Before you use a mask, answer three questions:

1. What do I want readers to look at?
2. Who is under the gray?
3. Would my argument survive without the mask?

## On the web

MapLibre has no inverted polygon renderer. The [web template](../web_template/) gets the same result by drawing the whole world as one polygon and cutting the city out of it as a hole.
