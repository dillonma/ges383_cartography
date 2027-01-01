# GES 383: Class schedule and readings

Spring 2027 · [Monday lecture and Wednesday lab, 2:30 to 5:00 p.m.](https://umbc.edu/academics/courses/ges-383/) · Sondheim 007

[Syllabus](SYLLABUS.md) · [Labs and rubric](labs/README.md) · [Mid-term project](midterm/README.md) · [Final project and rubric](final_project_spec.md) · [Due dates](#due-dates)

Each week pairs a question with a technique. Do the reading before the meeting where it appears. Bring the map you're working on to studio. Read, explore and look closely are preparation; optional readings are for going further. The numbered activities happen in class. No separate reading summaries.

**Bb** = posted to Blackboard. **DBM** = Brewer, Designing Better Maps. **Slocum** = Thematic Cartography and Geovisualization. **Axis** = [Axis Maps Cartography Guide](https://www.axismaps.com/guide). Chapters from DBM and Slocum are on Bb.

## Course sequence

- [Foundations](#part-1-foundations-of-map-design): Weeks 1 to 4, reference maps and design.
- [Thematic maps](#part-2-statistical-and-thematic-mapping): Weeks 5 to 10, statistical choices, power and the project proposal.
- [Basemaps and the web](#part-3-basemaps-and-the-web): Weeks 11 to 14, the project pair and gallery.

## Due dates

Work is due on Blackboard at the start of class unless noted. Bring drafts to critique; the lab grade is for the finished work. See [how critique is scored](SYLLABUS.md#grading). If dates change, follow the latest Blackboard announcement.

| Date | Due |
|---|---|
| Mon Feb 8 | Map Object 1 |
| Wed Feb 10 | Lab 1 draft |
| Mon Feb 15 | [Lab 1: Layout and type](labs/lab01_layout_hierarchy_type.md) |
| Mon Feb 22 | Map Object 2 |
| Wed Mar 3 | Lab 2 draft |
| Mon Mar 8 | [Lab 2: Choropleths](labs/lab02_choropleths_in_series.md) |
| Wed Mar 10 | [Project proposal](final_project_spec.md#proposal) |
| Fri Mar 12 | [Mid-term project: Patapsco Valley visitor panel](midterm/README.md) due on Blackboard at 2:30 p.m. Eastern. No class. |
| Mon Mar 22 | Map Object 3 |
| Wed Mar 24 | Lab 3 draft |
| Mon Mar 29 | [Lab 3: Counting](labs/lab03_counting_people_and_things.md) |
| Mon Apr 5 | [Project studio](final_project_spec.md#test-map): bring a rough map, no upload or grade |
| Wed Apr 7 | Lab 4 draft |
| Mon Apr 12 | [Lab 4: Multivariate maps](labs/lab04_multivariate_and_cartograms.md), Map Object 4 |
| Wed Apr 21 | Lab 5 draft |
| Mon Apr 26 | [Lab 5: Project basemap](labs/lab05_terrain_and_basemap.md) |
| Wed Apr 28 | Lab 6, Part A draft critique |
| Mon May 3 | [Lab 6: Web map](labs/lab06_tiles_for_the_web.md) and [project print draft](final_project_spec.md#draft-and-peer-review). Use the same web page for both. Review in class. |
| [Final exam slot, May 11 to 17](#finals-map-gallery) | Revised print and web maps, memo and portfolio at the start of the gallery |

---

## Part 1: Foundations of map design

### Week 1: What is a map?

**Question:** Who gets to make a map, and for whom?

**Mon Jan 25.** Course introduction. Compare the [two Baltimore layouts](course_outline.md) before opening QGIS.
- Mapping Activity 1: Add a map to the inspiration board. Name a reader and what you think they notice first.
- Create a GitHub account, start a portfolio folder and [see what you'll make](final_project_spec.md). No public posting or topic decision today.

**Wed Jan 27.** Getting data into QGIS with XYZ tiles and QuickOSM. Saving layers and their styles in a GeoPackage.
- Read: Slocum, Ch 1
- Read: Bb, Harley, "Deconstructing the Map"
- Optional: Crampton and Krygier, ["An Introduction to Critical Cartography"](https://acme-journal.org/index.php/acme/article/download/723/585/2396)
- Mapping Activity 2: Download OpenStreetMap data, save it in a GeoPackage and reopen one layer. What did your query leave out?

### Week 2: Map elements, layout, and visual hierarchy

**Question:** What is figure, and who becomes ground?

**Mon Feb 1.** Map elements, figure and ground, visual and intellectual hierarchy.
- Read: DBM, Ch 1
- Read: Axis, "Visual Hierarchy" and "Map Elements"
- Look closely: Figure 1 in [The Ground Rent Machine](https://www.tandfonline.com/doi/full/10.1080/24694452.2024.2353172)
- [Lab 1](labs/lab01_layout_hierarchy_type.md) assigned

**Wed Feb 3.** Studio: print layouts. [The city's shape in the legend](guides/city_in_the_legend.md) and [the inverted polygon fill](guides/inverted_polygon_fill.md).
- Mapping Activity 3: Organize and rename layers. Swap the order of two layers and show what disappears.
- Feb 5 is the [schedule adjustment deadline](https://registrar.umbc.edu/spring-undergraduate-academic-calendar/).

### Week 3: Typography and labeling

**Question:** Who gets to name a place?

**Mon Feb 8.** Type on maps: hierarchy, families, and placement.
- Read: DBM, Ch 5 and Ch 6
- Map Object 1 due: a map with type you love or hate

**Wed Feb 10.** Studio: rule-based labeling. Comparing OpenStreetMap and Overture place names in one neighborhood.
- Mapping Activity 4: Create and apply a type specification sheet using open-licensed fonts. Identify a label conflict you resolved.
- Lab 1 draft critique

### Week 4: Projections

**Question:** Which Baltimore, from where?

**Mon Feb 15.** What every projection distorts and why it matters. Why was the city in your legend stretched?
- Read: Slocum, chapters on map projections and selecting projections
- Lab 1 due

**Wed Feb 17.** Choosing projections for thematic maps. Coordinate reference systems in QGIS. GeoJSON and longitude and latitude.
- Mapping Activity 5: Pick a projection and compare the same outline in two coordinate systems. What would you trust each one to show?
- [Lab 2](labs/lab02_choropleths_in_series.md) assigned

---

## Part 2: Statistical and thematic mapping

### Week 5: Data for thematic maps

**Question:** What did the count decide before you opened the file?

**Mon Feb 22.** Enumeration units, the census and ACS, margins of error, and normalization.
- Read: Bb, Monmonier, How to Lie with Maps, selected chapter
- In class: study [Du Bois's 1900 charts and maps](https://www.loc.gov/pictures/item/2005679642/), Library of Congress. What account of Black life does the choice of comparison make possible?
- Map Object 2 due: a thematic map that you think misleads

**Wed Feb 24.** Classification: equal interval, quantile, natural breaks, and standard deviation.
- Read: Slocum, chapter on data classification
- Studio: join [ACS counts to Maryland tracts](data/README.md#marylandgpkg). Find an unmatched ID and distinguish a missing value from zero.
- Project clinic: [open a possible source](final_project_spec.md#proposal). Show a partner the field and geography you would map. No submission.

**Fri Feb 26.** The [mid-term project](midterm/README.md) opens at 2:30 p.m. Eastern. No class or submission. Download the [Patapsco data](downloads/ges383-patapsco.zip) for Monday. You have two weeks to make one visitor panel.

### Week 6: Color

**Question:** What does dark mean, and who does it fall on?

**Mon Mar 1.** Color theory. Sequential, diverging, and qualitative schemes.
- Mid-term studio: read the land-cover codes and design a palette for a visitor at Orange Grove. What does green imply about work in the valley?
- Read: DBM, Ch 7 and Ch 8
- Read: Bb, Brewer, Hatchard, and Harrower, "ColorBrewer in Print"
- Optional: Muth, ["Colors for race, ethnicity, and world regions"](https://www.datawrapper.de/blog/colors-for-race-ethnicity-world-regions)
- Optional: Crameri et al., ["The misuse of colour in science communication"](https://www.nature.com/articles/s41467-020-19160-7)
- Optional: Schloss et al., ["Mapping Color to Meaning in Colormap Data Visualizations"](https://ieeexplore.ieee.org/document/8454346/)

**Wed Mar 3.** Color vision deficiency and accessibility. A first interactive map with qgis2web.
- Read: Jenny and Kelso, ["Color Design for the Color Vision Impaired"](https://doi.org/10.14714/CP58.270)
- Mapping Activity 6: Test your park palette with Color Oracle or the QGIS color-vision preview. Name two classes you can or cannot distinguish. Use this check for the mid-term panel.
- Lab 2 draft critique

### Week 7: Counting people and things

**Question:** Is a person a dot?

**Mon Mar 8.** Proportional and graduated symbols.
- Read: Slocum, chapter on proportional symbol mapping
- Read: Axis, "Proportional Symbols"
- Lab 2 due
- [Lab 3](labs/lab03_counting_people_and_things.md) assigned
- Mid-term studio: aggregate 10 m cells to 50 m with Mode in QGIS. Hold map scale and extent fixed. Trace the Patapsco with and without a reference line.

**Wed Mar 10.** Dot density and dasymetric mapping. Building footprints from GeoParquet.
- [One-page project proposal](final_project_spec.md#proposal) due
- Read: Slocum, chapter on dot and dasymetric mapping
- Mapping Activity 7: Render the same tract with two dot values. Which pattern would you trust a reader to interpret?
- Mid-term studio: ask a visitor to find the river and explain the crossing. Revise the panel. No additional critique grade or upload today.

**Fri Mar 12.** [Mid-term project](midterm/README.md) due on Blackboard at **2:30 p.m. Eastern**. One PDF page, no memo. No class.

### Spring Break: March 14 to 21

No class or submission. Keep the first version of your Lab 3 maps for the critique after break.

### Week 8: Multivariate mapping

**Question:** Does crossing two variables explain anything?

**Mon Mar 22.** Bivariate and multivariate maps.
- Read: Slocum, chapter on multivariate mapping
- Read: Stevens, ["Bivariate Choropleth Maps: A How-to Guide"](https://www.joshuastevens.net/cartography/make-a-bivariate-choropleth-map/)
- Map Object 3 due: a bivariate or multivariate map

**Wed Mar 24.** Studio: building a bivariate choropleth. Reading FlatGeobuf from a URL.
- Lab 3 draft critique
- Return to your proposal with feedback. Confirm a usable layer or switch to the [fallback route](final_project_spec.md#change-of-plan) before investing in layout.

### Week 9: Cartograms and critical cartography

**Question:** Who drew these lines, and what did their colors do?

**Mon Mar 29.** Cartograms and value-by-alpha maps.
- Read: Axis, "Cartograms"
- Lab 3 due
- [Lab 4](labs/lab04_multivariate_and_cartograms.md) assigned

**Wed Mar 31.** Maps, power, and dispossession: redlining in Baltimore.
- Explore: [Mapping Inequality, Baltimore](https://dsl.richmond.edu/panorama/redlining/map/MD/Baltimore/)
- Read: Bb, Bergmann and Morrill, ["William Wheeler Bunge: Radical Geographer (1928 to 2013)"](https://www.tandfonline.com/doi/full/10.1080/24694452.2017.1366153)
- Read: D'Ignazio, ["The Detroit Geographic Expedition and Institute"](https://civic.mit.edu/index.html%3Fp=220.html)
- Optional: Maharawal and McElroy, ["The Anti-Eviction Mapping Project"](https://www.tandfonline.com/doi/full/10.1080/24694452.2017.1365583)
- Mapping Activity 8: Recolor a Baltimore Home Owners' Loan Corporation (HOLC) map using the [Mapping Inequality data](https://dsl.richmond.edu/panorama/redlining/data). Compare your version with the original and identify whose judgment the original colors encode. No second Lab 4 page is due.
- Apr 2 is the [last day to withdraw from individual courses](https://registrar.umbc.edu/spring-undergraduate-academic-calendar/).

### Week 10: Feminist, Black, and persuasive cartographies

**Question:** Who is this map accountable to, and what should it withhold?

**Mon Apr 5.** Feminist cartography and data feminism.
- Read: D'Ignazio and Klein, [Data Feminism](https://data-feminism.mitpress.mit.edu/), Introduction and Ch 1
- Read: Bb, Kelly, "Mapping Bodies, Designing Feminist Icons"
- Optional: Alderman, Inwood, and Bottone on [Black counter-mapping](https://www.sciencedirect.com/science/article/pii/S0016718521000300)
- Optional: McKittrick, ["On plantations, prisons, and a black sense of place"](https://www.tandfonline.com/doi/abs/10.1080/14649365.2011.624280)
- Optional: Kwan, ["Feminist Visualization"](https://doi.org/10.1111/1467-8306.00309)
- [Project test map](final_project_spec.md#test-map): show a rough QGIS view, then change one choice. Ask a partner what changed in their reading. No upload or grade.

**Wed Apr 7.** Persuasion, emotion, and rhetoric. Copying the [web template](web_template/).
- Read: Bb, Muehlenhaus, "If Looks Could Kill"
- Mapping Activity 9: On the sample page, toggle the mask and rewrite its caption for a different audience. Identify one change you would make to the interaction.
- Lab 4 draft critique

---

## Part 3: Basemaps and the web

### Week 11: Terrain and basemap design

**Question:** Where is the light coming from?

**Mon Apr 12.** What basemaps do: support the thematic layer without competing with it.
- Read: DBM, Ch 2
- Lab 4 due
- [Lab 5](labs/lab05_terrain_and_basemap.md) assigned. Bring the thematic layer from your April 5 test. Choose an extent small enough to tile.
- Map Object 4 due: your favorite or least favorite basemap

**Wed Apr 14.** Hillshades, contours, and hypsometric tints. Cloud Optimized GeoTIFF.
- Read: Slocum, chapter on representing terrain
- Explore: Patterson, [Shaded Relief](http://www.shadedrelief.com/)
- Mapping Activity 10: Start a terrain specification sheet. Record where the same valley reads differently under a second light direction.

### Week 12: Scale, generalization, and tiles

**Question:** What disappears when you zoom out?

**Mon Apr 19.** How one map becomes many zoom levels.
- Read: Slocum, chapter on scale and generalization
- Read: Axis, "Map Interaction"
- [Lab 6](labs/lab06_tiles_for_the_web.md) assigned. Plan a small test extent on a copy of Lab 5. Wait for critique before the full export.

**Wed Apr 21.** Web Mercator, zoom levels, and z/x/y tiles. Raster tiles from a QGIS project.
- Read: QGIS documentation, ["Generate XYZ tiles"](https://docs.qgis.org/4.4/en/docs/user_manual/processing_algs/qgis/rastertools.html)
- Lab 5 draft critique. Compare the basemap alone and with the project layer. Start your print layout from this overlay.

### Week 13: Vector tiles and publishing

**Question:** Who owns the basemap?

**Mon Apr 26.** Vector tiles, PMTiles, and MapLibre styles.
- Read: QGIS documentation, ["Write vector tiles"](https://docs.qgis.org/4.4/en/docs/user_manual/processing_algs/qgis/vectortiles.html)
- Read: Protomaps, ["PMTiles Concepts"](https://docs.protomaps.com/pmtiles/)
- Lab 5 due

**Wed Apr 28.** Publishing on GitHub Pages with MapLibre.
- Read: Bb, Thatcher, O'Sullivan, and Mahmoudi, "Data Colonialism through Accumulation by Dispossession"
- Discussion: platforms, OpenStreetMap, and the politics of free tiles
- Lab 6, Part A draft critique: test the page at two scales with a partner. Private local sites are welcome.

### Week 14: Studio and peer review

**Question:** What will your map do in the world?

**Mon May 3.** [Project draft and peer review](final_project_spec.md#draft-and-peer-review).
- Submit Lab 6, including the working web map. Submit your print draft and point to the same web map. No second web build.
- Exchange one written reading of the pair in class. Record a revision decision by the end of the meeting.

**Wed May 5.** Final project studio and portfolio workshop. Last class meeting.
- Test the revision with a new reader. Check credits, links, descriptions and the two revised lab selections. No new lab.

### Finals: map gallery

The [undergraduate calendar](https://registrar.umbc.edu/spring-undergraduate-academic-calendar/) puts exams on May 11 to 17. Our exact [Registrar's slot](https://registrar.umbc.edu/calendars/final-exams/) will be announced on Blackboard. Submit the [portfolio](final_project_spec.md#final-maps-and-portfolio) there at the start of our slot. Be ready to show the two versions and one change you made after critique. No slides or paid printing.
