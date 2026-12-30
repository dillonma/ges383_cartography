# GES 383: Statistical and Thematic Cartography

Proposed course outline, Spring 2027. Mondays and Wednesdays, 2:30 to 4:00 PM, Sondheim 007.

Students learn cartography in QGIS by making maps of Baltimore, and they learn to ask what each design choice and each file format does politically. Every class week pairs three things: a critical question, a QGIS technique, and one format or technology that the week's map needs.

## What stays and what changes

Your current syllabus is the base. The weekly sequence, dates, six labs, critiques, map objects, grading weights, and final project all stay.

| Now | Proposed |
|---|---|
| GitHub account needed by Week 11 | GitHub from Week 1, with something published every few weeks |
| New formats concentrated in Weeks 11 to 13 | One format a week, introduced when a map needs it |
| Critical theory concentrated in Weeks 9 and 10 | A critical question every week; Weeks 9 and 10 become the point where students build their own counter-maps |
| Legend symbols for outlines not covered | The outline's legend entry is drawn from the city's own boundary file |
| Highlighting a single place not covered | Inverted polygon fill, taught in Week 2 and reused through the web map |
| Color week covers schemes and accessibility | Color week also asks what dark means |
| QGIS "current Long Term Release" | QGIS 4.4 for the whole semester; the labs will have 4.4.0 |
| Lab 6 assigned April 26, due May 3, the day the final draft is due | Lab 6 assigned April 19 in two parts, still due May 3 |

## Four questions for every map

These four questions replace a generic lab reflection. The 250 to 500 word length stays the same.

1. Who or what was counted, by whom, and who is missing?
2. What does dark mean here, and who does it fall on?
3. What is outside the outline?
4. Who owns the data, the tiles, and the software underneath this map?

The fourth question puts the formats inside the argument. Overture Maps, for example, was founded by Amazon Web Services, Meta, Microsoft, and TomTom ([Overture](https://overturemaps.org/announcements/2026/overture-maps-foundation-reaches-50-members-as-industry-converges-on-open-data-to-ground-ai/)), and Marc Prioleau, speaking as its executive director in 2025, put OpenStreetMap's share of its records at about 40 percent ([OpenStreetMap Wiki](https://wiki.openstreetmap.org/wiki/Overture_Maps)). Students can ask whose unpaid labor becomes whose infrastructure while they are using the file.

## The city's shape in the legend

The model is Figure 1 in [The Ground Rent Machine](https://www.tandfonline.com/doi/full/10.1080/24694452.2024.2353172) (Jurjevich and Mahmoudi 2024). The data classes keep ordinary rectangles. Only the "Baltimore City" entry changes: its symbol is the outline of the city, taken from the same boundary file as the map.

![The city's shape in the legend](guides/img/legend_city_outline.png)

QGIS calls this a legend patch shape ([QGIS 4.4 style manager](https://docs.qgis.org/4.4/en/docs/user_manual/style_library/style_manager.html)). I built and exported the map above in QGIS 4.4.0, the lab version. Students copy the city feature, paste its coordinates into the Style Manager, and assign the shape to one legend entry. The full steps are in [guides/city_in_the_legend.md](guides/city_in_the_legend.md).

**The projection lesson.** The pasted shape has no coordinate system of its own. In longitude and latitude, the city came out about 28 percent too wide in my test. In Maryland State Plane it looks right. Students see the mistake in Week 2 and explain it in Week 4.

**The critical lesson.** A boundary file is a claim about what the city is. The legal boundary includes the harbor. The Census shoreline file leaves out about 6 percent of that area, mostly water. Students say which file they used and why.

## Highlighting with an inverted polygon fill

An inverted polygon fill colors everything outside a polygon ([QGIS 4.4 vector properties](https://docs.qgis.org/4.4/en/docs/user_manual/working_with_vector/vector_properties.html)). Students add the city boundary a second time, set it to Inverted Polygons, and use a translucent gray. The city keeps its full color and the rest recedes.

![The city highlighted with an inverted polygon fill](guides/img/inverted_polygon_mask.png)

The full steps, including how to highlight a single neighborhood, are in [guides/inverted_polygon_fill.md](guides/inverted_polygon_fill.md).

**What the highlight hides.** These two maps use the same data. In the 2020 to 2024 American Community Survey, 260,785 of the 600,408 Black residents of the city and county, or 43 percent, live in the county ([Census table B02001](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b02001.dat)). Shading the county makes the city easier to see and pushes those residents into the background. It also cuts the band of majority-Black tracts that crosses the city's northwest line. Highlighting is an argument about where a problem begins and ends.

**What it does to color.** The gray changes every color beneath it, so county tracts no longer match the legend. Students must either say so on the map or stop asking readers to compare the two areas.

## Week by week

### Part 1: Foundations of map design

| Week | Critical question | In QGIS | Format or technology |
|---|---|---|---|
| **1.** Jan 25, 27<br>What is a map? | Who gets to make one, and for whom? | Interface, QuickOSM, first styled map | GitHub repository and Pages. GeoPackage, which holds layers and [their styles](https://docs.qgis.org/4.4/en/docs/user_manual/introduction/general_tools.html) in one file |
| **2.** Feb 1, 3<br>Layout and hierarchy | What is figure, and who becomes ground? | Print layouts, the city's shape in the legend, highlighting with an inverted polygon fill | WKT, SVG, PDF |
| **3.** Feb 8, 10<br>Type and labeling | Who gets to name a place? | Rule-based labels, type specification sheet with open-licensed fonts | GeoParquet: compare OpenStreetMap and Overture names for one neighborhood |
| **4.** Feb 15, 17<br>Projections | Which Baltimore, from where? | Reprojecting, comparing distortion, fixing the stretched legend shape | GeoJSON and coordinate reference systems |

### Part 2: Statistical and thematic mapping

| Week | Critical question | In QGIS | Format or technology |
|---|---|---|---|
| **5.** Feb 22, 24<br>Data and classification | What did the count decide before you opened the file? | Joins, normalization, margins of error, class breaks, [histograms in the layout](https://changelog.qgis.org/en/version/4.2/) | Census tables as CSV, joined and saved to GeoPackage |
| **6.** Mar 1, 3<br>Color | What does dark mean, and who does it fall on? | Sequential, diverging, and qualitative ramps, [color-vision preview](https://docs.qgis.org/4.4/en/docs/user_manual/introduction/qgis_gui.html) | Shareable QGIS style files. First interactive map with [qgis2web](https://plugins.qgis.org/plugins/qgis2web/) |
| **7.** Mar 8, 10<br>Counting people and things | Is a person a dot? | Proportional symbols, dot density, dasymetric mapping | Overture building footprints with the [GeoParquet Downloader](https://plugins.qgis.org/plugins/qgis_plugin_gpq_downloader/) |
| **Break** | Mar 14 to 21 | | |
| **8.** Mar 22, 24<br>Multivariate maps | Does crossing two variables explain anything? | [Bivariate renderer](https://plugins.qgis.org/plugins/BivariateRenderer/), 3×3 key | FlatGeobuf, read directly from a URL |
| **9.** Mar 29, 31<br>Cartograms and redlining | Who drew these lines, and what did their colors do? | [Cartograms](https://plugins.qgis.org/plugins/cartogram3/), value-by-alpha, recoloring the HOLC map, highlighting one graded area | One dataset in three formats: Mapping Inequality as [GeoPackage](https://dsl.richmond.edu/panorama/redlining/data), and as [GeoParquet and PMTiles](https://source.coop/cboettig/mappinginequality) |
| **10.** Apr 5, 7<br>Feminist, Black, and persuasive cartographies | Who is this map accountable to, and what should it withhold? | Custom SVG symbols, uncertain and partial borders, annotation | A MapLibre page with the same city legend and mask; GeoJSON; licenses and consent |

### Part 3: Basemaps and the web

| Week | Critical question | In QGIS | Format or technology |
|---|---|---|---|
| **11.** Apr 12, 14<br>Terrain and basemaps | Where is the light coming from? | Hillshade, contours, tints, blending, light direction | Cloud Optimized GeoTIFF from [USGS 3DEP](https://www.usgs.gov/faqs/what-types-elevation-datasets-are-available-what-formats-do-they-come-and-where-can-i-download); browsing a STAC catalog |
| **12.** Apr 19, 21<br>Scale, generalization, raster tiles | What disappears when you zoom out? | Simplifying shared borders, scale-dependent styling, XYZ tiles | Web Mercator, z/x/y tiles, [WebP tiles](https://qgis.org/project/visual-changelogs/visualchangelog44/) |
| **13.** Apr 26, 28<br>Vector tiles and publishing | Who owns the basemap? | [QGIS2VectorTiles](https://plugins.qgis.org/plugins/QGIS2VectorTiles/) export | PMTiles, MapLibre styles, GitHub Pages |
| **14.** May 3, 5<br>Studio and peer review | What will your map do in the world? | Revision | Finished public portfolio |

The map gallery takes place in the final exam slot, May 11 to 17.

## The six labs

Each stays at 7.5 percent, with a draft critique and a final version.

| Lab | Assigned, draft, due | What changes |
|---|---|---|
| **1. Layout, hierarchy, type** | Feb 1, Feb 10, Feb 15 | The neighborhood is highlighted with an inverted polygon fill, and its outline appears in the legend. Students defend the boundary they used |
| **2. Choropleths in series** | Feb 17, Mar 3, Mar 8 | Adds a city and county pair: the same choropleth with and without the county shaded. Students say what each version argues |
| **3. Counting people and things** | Mar 8, Mar 24, Mar 29 | Building footprints refine the dasymetric map. Students identify who the dots misplace |
| **4. Multivariate maps and cartograms** | Mar 29, Apr 7, Apr 12 | Adds a recolored HOLC map |
| **5. Terrain and basemap** | Apr 12, Apr 21, Apr 26 | Uses cloud-hosted elevation. Students justify their light direction, since valleys can read as ridges ([Biland and Çöltekin](https://www.tandfonline.com/doi/abs/10.1080/15230406.2016.1185647)) |
| **6. Tiles for the web** | Apr 19, Apr 28, May 3 | Part A is raster tiles, Part B is vector tiles. Because students have been publishing since January, this lab changes the tile source, not the whole workflow |

**Data note for Lab 2.** The 2021 to 2025 American Community Survey five-year estimates are scheduled for January 21, 2027 ([Census Bureau](https://www.census.gov/newsroom/press-releases/2026/acs-5-year-release-date.html)), four days before the first class. The lab can use brand-new data, with 2020 to 2024 as the backup.

## Reading additions

Existing readings stay. Swap these in where you want them; most weeks should gain at most one.

| Week | Reading | Why |
|---|---|---|
| 1 | Crampton and Krygier, [An Introduction to Critical Cartography](https://acme-journal.org/index.php/acme/article/download/723/585/2396) | A more accessible partner for Harley |
| 2 | Jurjevich and Mahmoudi, [The Ground Rent Machine](https://www.tandfonline.com/doi/full/10.1080/24694452.2024.2353172), Figure 1 | The model for the legend, and an argument that needs the county |
| 3 or 10 | McKittrick, [On plantations, prisons, and a black sense of place](https://www.tandfonline.com/doi/abs/10.1080/14649365.2011.624280) | What resists being mapped at all |
| 5 or 6 | Du Bois's 1900 charts and maps, [Library of Congress](https://www.loc.gov/pictures/item/2005679642/) | Statistical cartography as a Black radical practice. Students remake one plate in QGIS |
| 6 | Crameri et al., [The misuse of colour in science communication](https://www.nature.com/articles/s41467-020-19160-7) | How ramps distort data |
| 6 | Schloss et al., [Mapping Color to Meaning](https://ieeexplore.ieee.org/document/8454346/) | When readers take dark to mean more |
| 6 | Muth, [Colors for race, ethnicity, and world regions](https://www.datawrapper.de/blog/colors-for-race-ethnicity-world-regions) | Color choice as racial representation |
| 9 | Maharawal and McElroy, [The Anti-Eviction Mapping Project](https://www.tandfonline.com/doi/full/10.1080/24694452.2017.1365583) | Mapping dispossession with the people facing it |
| 10 | Alderman, Inwood, and Bottone, [on Black counter-mapping](https://www.sciencedirect.com/science/article/pii/S0016718521000300) | Connects the Baltimore maps to a longer tradition |
| 10 | Kelly, [on feminist border symbols](https://doi.org/10.14714/CP93.1406) | Turns critique into line symbols students can build |
| 10 | Kwan, [Feminist Visualization](https://doi.org/10.1111/1467-8306.00309) | GIS as a feminist method |

## Software and formats

**Use QGIS 4.4 from the first day.** The labs will have 4.4.0. The current Long Term Release is 3.44, but 4.4 takes its place on March 26, 2027 ([QGIS roadmap](https://qgis.org/resources/roadmap/)), the first week after spring break. Starting on 4.4 avoids a mid-semester switch. Students who install at home in January may get a later 4.4 release; the demo project opens in both 4.4.0 and 4.4.1. The key plugins above all list 4.x support. The older STAC API Browser plugin does [not](https://plugins.qgis.org/plugins/qgis_stac/), so use the STAC browser built into QGIS.

**Limit what is assessed.** Students should leave fluent in GeoPackage, GeoJSON, and PMTiles. The other formats get about 20 minutes and a prepared file. The course should not become a tour of file extensions.

**Three technical cautions**

- QGIS opens PMTiles as an ordinary vector layer, not as styled vector tiles ([QGIS issue tracker](https://github.com/qgis/QGIS/issues/68415)). Students should check their results in the browser.
- GitHub Pages can host PMTiles within a 1 GB site limit ([Protomaps](https://docs.protomaps.com/pmtiles/cloud-storage)), but MapLibre hosts its own PMTiles demos elsewhere because Cloudflare's network corrupted partial-file requests to Pages ([MapLibre demo tiles](https://raw.githubusercontent.com/maplibre/demotiles/gh-pages/README.md)). Test one before Week 13 and keep the XYZ tiles as a fallback.
- Portfolios are public. Let students use a pseudonymous GitHub account or submit privately.

## GitHub repository

This follows the structure of your [GES 779 repository](https://github.com/dillonma/ges779_advspatialstats).

```text
ges383_cartography/
  README.md               Course overview and the four questions
  SCHEDULE.md             Dates, readings, due dates
  course_outline.md       This document
  final_project_spec.md
  guides/                 Step-by-step techniques, with figures
  labs/                   Shared requirements and six lab briefs
  data/                   Baltimore data and a demo QGIS project
  data_prep/              Scripts that rebuild the data, project, and figures
  styles/                 Legend shapes and mask fills to import into QGIS
  web_template/           MapLibre starter page students copy
  LICENSE
```

Labs live in the course repository. Students publish from their own repositories.

## Before January 25

1. Open the demo project on a computer in Sondheim 007.
2. On the same computer, install the plugins, open a GeoParquet file, and export PMTiles. Repeat on a Mac.
3. Publish one small PMTiles map to GitHub Pages and open it on a phone.
4. Update the syllabus: room, GitHub from Week 1, QGIS 4.4, and the Lab 6 dates.
5. Decide whether sharing student maps is opt-in. I recommend yes.

## Appendix: the city's shape, ready to paste

Legal boundary of Baltimore City, Maryland State Plane meters (EPSG:26985), simplified to 100 meters. Source: [Census TIGERweb](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1).

```text
Polygon ((424876 189336, 424931 178895, 433525 174099, 435992 171113, 438864 169994, 440420 171235, 440611 171413, 440632 172357, 440517 189415, 424876 189336))
```
