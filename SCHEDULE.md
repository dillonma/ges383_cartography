# GES 383: Class Schedule

Spring 2027. Mondays and Wednesdays, 2:30 to 4:00 PM, Sondheim 007.

Dates may change. If this page conflicts with a more recent announcement on Blackboard, follow the announcement.

**Bb** = posted to Blackboard. **DBM** = Brewer, Designing Better Maps. **Slocum** = Thematic Cartography and Geovisualization. **Axis** = [Axis Maps Cartography Guide](https://www.axismaps.com/guide). **Optional** readings are additions to the original syllabus.

## Due dates

| Date | Due |
|---|---|
| Mon Feb 8 | Map Object 1 |
| Wed Feb 10 | Lab 1 draft |
| Mon Feb 15 | **Lab 1** |
| Mon Feb 22 | Map Object 2 |
| Wed Mar 3 | Lab 2 draft |
| Mon Mar 8 | **Lab 2** |
| Mon Mar 22 | Map Object 3 |
| Wed Mar 24 | Lab 3 draft |
| Mon Mar 29 | **Lab 3** |
| Mon Apr 5 | Final project proposal |
| Wed Apr 7 | Lab 4 draft |
| Mon Apr 12 | **Lab 4**, Map Object 4 |
| Wed Apr 21 | Lab 5 draft |
| Mon Apr 26 | **Lab 5** |
| Wed Apr 28 | Lab 6, Part A check-in |
| Mon May 3 | **Lab 6**, final project draft |
| Final exam slot, May 11 to 17 | Final web map, print map, and portfolio |

---

## Part 1: Foundations of map design

### Week 1: What is a map?

**Question:** Who gets to make a map, and for whom?

**Mon Jan 25.** Course introduction.
- Mapping Activity 1: Introductions and map inspiration board
- Create a GitHub account and your portfolio repository

**Wed Jan 27.** Getting data into QGIS with XYZ tiles and QuickOSM. Saving layers and their styles in a GeoPackage.
- Read: Slocum, Ch 1
- Read: Bb, Harley, "Deconstructing the Map"
- Optional: Crampton and Krygier, ["An Introduction to Critical Cartography"](https://acme-journal.org/index.php/acme/article/download/723/585/2396)
- Mapping Activity 2: Download and save OpenStreetMap data

### Week 2: Map elements, layout, and visual hierarchy

**Question:** What is figure, and who becomes ground?

**Mon Feb 1.** Map elements, figure and ground, visual and intellectual hierarchy.
- Read: DBM, Ch 1
- Read: Axis, "Visual Hierarchy" and "Map Elements"
- Look closely: Figure 1 in [The Ground Rent Machine](https://www.tandfonline.com/doi/full/10.1080/24694452.2024.2353172)
- [Lab 1](labs/lab01_layout_hierarchy_type.md) assigned

**Wed Feb 3.** Studio: print layouts. [The city's shape in the legend](guides/city_in_the_legend.md) and [the inverted polygon fill](guides/inverted_polygon_fill.md).
- Mapping Activity 3: Organize and rename map layers
- Feb 5 is the schedule adjustment deadline

### Week 3: Typography and labeling

**Question:** Who gets to name a place?

**Mon Feb 8.** Type on maps: hierarchy, families, and placement.
- Read: DBM, Ch 5 and Ch 6
- Map Object 1 due: a map with type you love or hate

**Wed Feb 10.** Studio: rule-based labeling. Comparing OpenStreetMap and Overture place names in one neighborhood.
- Mapping Activity 4: Create and apply a type specification sheet, using open-licensed fonts
- Lab 1 draft critique

### Week 4: Projections

**Question:** Which Baltimore, from where?

**Mon Feb 15.** What every projection distorts and why it matters. Why was the city in your legend stretched?
- Read: Slocum, chapters on map projections and selecting projections
- Lab 1 due

**Wed Feb 17.** Choosing projections for thematic maps. Coordinate reference systems in QGIS. GeoJSON and longitude and latitude.
- Mapping Activity 5: Pick a projection
- [Lab 2](labs/lab02_choropleths_in_series.md) assigned

---

## Part 2: Statistical and thematic mapping

### Week 5: Data for thematic maps

**Question:** What did the count decide before you opened the file?

**Mon Feb 22.** Enumeration units, the census and ACS, margins of error, and normalization.
- Read: Bb, Monmonier, How to Lie with Maps, selected chapter
- Optional: [Du Bois's 1900 charts and maps](https://www.loc.gov/pictures/item/2005679642/), Library of Congress
- Map Object 2 due: a thematic map that you think misleads

**Wed Feb 24.** Classification: equal interval, quantile, natural breaks, and standard deviation.
- Read: Slocum, chapter on data classification
- Studio: joining ACS tables to tracts

### Week 6: Color

**Question:** What does dark mean, and who does it fall on?

**Mon Mar 1.** Color theory. Sequential, diverging, and qualitative schemes.
- Read: DBM, Ch 7 and Ch 8
- Read: Bb, Brewer, Hatchard, and Harrower, "ColorBrewer in Print"
- Optional: Muth, ["Colors for race, ethnicity, and world regions"](https://www.datawrapper.de/blog/colors-for-race-ethnicity-world-regions)
- Optional: Crameri et al., ["The misuse of colour in science communication"](https://www.nature.com/articles/s41467-020-19160-7)
- Optional: Schloss et al., ["Mapping Color to Meaning in Colormap Data Visualizations"](https://ieeexplore.ieee.org/document/8454346/)

**Wed Mar 3.** Color vision deficiency and accessibility. A first interactive map with qgis2web.
- Read: Jenny and Kelso, ["Color Design for the Color Vision Impaired"](https://doi.org/10.14714/CP58.270)
- Mapping Activity 6: Test your map with Color Oracle or the QGIS color-vision preview
- Lab 2 draft critique

### Week 7: Counting people and things

**Question:** Is a person a dot?

**Mon Mar 8.** Proportional and graduated symbols.
- Read: Slocum, chapter on proportional symbol mapping
- Read: Axis, "Proportional Symbols"
- Lab 2 due
- [Lab 3](labs/lab03_counting_people_and_things.md) assigned

**Wed Mar 10.** Dot density and dasymetric mapping. Building footprints from GeoParquet.
- Read: Slocum, chapter on dot and dasymetric mapping
- Studio: dot density in QGIS

### Spring Break: March 14 to 21

### Week 8: Multivariate mapping

**Question:** Does crossing two variables explain anything?

**Mon Mar 22.** Bivariate and multivariate maps.
- Read: Slocum, chapter on multivariate mapping
- Read: Stevens, ["Bivariate Choropleth Maps: A How-to Guide"](https://www.joshuastevens.net/cartography/make-a-bivariate-choropleth-map/)
- Map Object 3 due: a bivariate or multivariate map

**Wed Mar 24.** Studio: building a bivariate choropleth. Reading FlatGeobuf from a URL.
- Lab 3 draft critique

### Week 9: Cartograms and critical cartography

**Question:** Who drew these lines, and what did their colors do?

**Mon Mar 29.** Cartograms and value-by-alpha maps.
- Read: Axis, "Cartograms"
- Lab 3 due
- [Lab 4](labs/lab04_multivariate_and_cartograms.md) assigned

**Wed Mar 31.** Maps, power, and dispossession: redlining in Baltimore.
- Explore: [Mapping Inequality, Baltimore](https://dsl.richmond.edu/panorama/redlining/map/MD/Baltimore/)
- Read: Bb, Bergmann and Morrill, "William Wheeler Bunge: Radical Geographer (1928 to 2013)"
- Read: D'Ignazio, ["The Detroit Geographic Expedition and Institute"](https://civic.mit.edu/index.html%3Fp=220.html)
- Optional: Maharawal and McElroy, ["The Anti-Eviction Mapping Project"](https://www.tandfonline.com/doi/full/10.1080/24694452.2017.1365583)
- Apr 2 is the last day to withdraw from individual courses

### Week 10: Feminist, Black, and persuasive cartographies

**Question:** Who is this map accountable to, and what should it withhold?

**Mon Apr 5.** Feminist cartography and data feminism.
- Read: D'Ignazio and Klein, [Data Feminism](https://data-feminism.mitpress.mit.edu/), Introduction and Ch 1
- Read: Bb, Kelly, "Mapping Bodies, Designing Feminist Icons"
- Optional: Alderman, Inwood, and Bottone on [Black counter-mapping](https://www.sciencedirect.com/science/article/pii/S0016718521000300)
- Optional: McKittrick, ["On plantations, prisons, and a black sense of place"](https://www.tandfonline.com/doi/abs/10.1080/14649365.2011.624280)
- Optional: Kwan, ["Feminist Visualization"](https://doi.org/10.1111/1467-8306.00309)
- [Final project](final_project_spec.md) proposal due

**Wed Apr 7.** Persuasion, emotion, and rhetoric. Copying the [web template](web_template/).
- Read: Bb, Muehlenhaus, "If Looks Could Kill"
- Lab 4 draft critique

---

## Part 3: Basemaps and the web

### Week 11: Terrain and basemap design

**Question:** Where is the light coming from?

**Mon Apr 12.** What basemaps do: support the thematic layer without competing with it.
- Read: DBM, Ch 2
- Lab 4 due
- [Lab 5](labs/lab05_terrain_and_basemap.md) assigned
- Map Object 4 due: your favorite or least favorite basemap

**Wed Apr 14.** Hillshades, contours, and hypsometric tints. Cloud Optimized GeoTIFF.
- Read: Slocum, chapter on representing terrain
- Explore: Patterson, [Shaded Relief](http://www.shadedrelief.com/)
- Mapping Activity 7: Build a terrain spec sheet

### Week 12: Scale, generalization, and tiles

**Question:** What disappears when you zoom out?

**Mon Apr 19.** How one map becomes many zoom levels.
- Read: Slocum, chapter on scale and generalization
- Read: Axis, "Map Interaction"
- [Lab 6](labs/lab06_tiles_for_the_web.md) assigned

**Wed Apr 21.** Web Mercator, zoom levels, and z/x/y tiles. Raster tiles from a QGIS project.
- Read: QGIS documentation, ["Generate XYZ tiles"](https://docs.qgis.org/4.4/en/docs/user_manual/processing_algs/qgis/rastertools.html)
- Lab 5 draft critique

### Week 13: Vector tiles and publishing

**Question:** Who owns the basemap?

**Mon Apr 26.** Vector tiles, PMTiles, and MapLibre styles.
- Read: QGIS documentation, ["Write vector tiles"](https://docs.qgis.org/4.4/en/docs/user_manual/processing_algs/qgis/vectortiles.html)
- Read: Protomaps, ["PMTiles Concepts"](https://docs.protomaps.com/pmtiles/)
- Lab 5 due

**Wed Apr 28.** Publishing on GitHub Pages with MapLibre.
- Read: Bb, Thatcher, O'Sullivan, and Mahmoudi, "Data Colonialism through Accumulation by Dispossession"
- Discussion: platforms, OpenStreetMap, and the politics of free tiles
- Lab 6, Part A check-in

### Week 14: Studio and peer review

**Question:** What will your map do in the world?

**Mon May 3.** Peer review.
- Final project draft due
- Lab 6 due

**Wed May 5.** Final project studio and portfolio workshop. Last class meeting.

### Finals: map gallery

The gallery takes place in our final exam slot between May 11 and 17. The final web map, print map, and portfolio URL are due at the start.
