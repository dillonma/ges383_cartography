# What happens at the Baltimore City line?

[Course home](README.md) · [Syllabus](SYLLABUS.md) · [Week 2](SCHEDULE.md#week-2-map-elements-layout-and-visual-hierarchy) · [Lab 2](labs/lab02_choropleths_in_series.md)

Open [the QGIS demo and its data](data/README.md). Choose Project > Layouts > 1 Outline only. Before you read the legend, point to a pattern. Does it stop at the city line?

![Unmasked choropleth of the percentage of residents classified by the ACS as Black or African American alone. Several adjacent high-percentage tracts extend northwest from Baltimore City into Baltimore County.](guides/img/legend_city_outline.png)

## One outline, two jobs

In the layout, the boundary locates the city. In the legend, the same geometry identifies the line. The five statistical classes keep ordinary rectangles because they encode values, not places. Compare Figure 1 in Jurjevich and Mahmoudi's [The Ground Rent Machine](https://www.tandfonline.com/doi/full/10.1080/24694452.2024.2353172) with this updated example.

Try [making the legend patch](guides/city_in_the_legend.md). Use Maryland State Plane meters (EPSG:26985). Pasting coordinates in degrees instead changes the proportions. Then compare `city_legal` with `city_shoreline`. Which version of the harbor belongs in a map of a legal jurisdiction? What if you're showing where people live?

## Same tracts, different foreground

Open layout 2 City highlighted. The [inverted polygon fill](guides/inverted_polygon_fill.md) shades the area outside the city. It does not filter out a single tract.

![The same data and breaks with a gray mask over the county. The band crossing the northwest line is harder to follow. The statistical legend now describes the unshaded part of the map.](guides/img/inverted_polygon_mask.png)

Follow one tract across the two layouts. Does its color still match its legend entry? If the county remains part of the comparison, try a different line weight, a label or a second view instead of shading it.

## Check the argument

In the [course GeoPackage](data/README.md), group the tract layer by `place` and sum the field `black`. This is the [2020–2024 ACS B02001](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b02001.dat) estimate for one Census race category, “Black or African American alone.” It is not a count of everyone who identifies as Black.

| Tract group | Sum of estimates |
|:--|--:|
| Baltimore City | 339,623 |
| Baltimore County | 260,785 |
| Both jurisdictions | 600,408 |

About 43 percent of that combined estimate is in the county. We divided the county sum by the combined sum. We did not average the tract percentages, count dark polygons or measure their area. These are survey estimates, not exact totals.

A city agency may need to see precisely where its jurisdiction ends. A regional housing coalition may need to see where that line interrupts a pattern. Neither map tells us who sets rents or who has the power to move. What would you need to add, withhold or investigate before making that claim?

**Try it in your own project:** Hold the data still and change one decision. Let someone else describe the difference. Save the version that best serves the reader, even if it uses the simpler technique.
