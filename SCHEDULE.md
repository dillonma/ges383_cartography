# GES 383: Class schedule and readings

Spring 2027 · [Monday lecture and Wednesday lab, 2:30 to 5:00 p.m.](https://umbc.edu/academics/courses/ges-383/) · Sondheim 007

[Syllabus](SYLLABUS.md) · [Labs and rubric](labs/README.md) · [Mid-term project](midterm/README.md) · [Final project and rubric](final_project_spec.md) · [Due dates](#due-dates)

Each week pairs a question with a technique. Do the reading before the meeting where it appears. Bring the map you're working on to studio. Read, explore and look closely are preparation; optional readings are for going further. The numbered activities happen in class. No separate reading summaries.

Use the [full reading list](READINGS.md) for the exact selections, access options and alternatives. **DBM** is Brewer, 2nd ed.; **Slocum** is Slocum et al., 4th ed.; **Axis** is the [Axis Maps guide](https://www.axismaps.com/guide). The [visual guide](guides/reading_maps.md) puts the two Du Bois plates beside questions to try in QGIS.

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

[Week 1 readings and alternatives](READINGS.md#week-1)

**Question:** Who gets to make a map, and for whom?

**Mon Jan 25.** Course introduction. Compare the [two Baltimore layouts](course_outline.md) before opening QGIS.
- Mapping Activity 1: Add a map to the inspiration board. Name a reader and what you think they notice first.
- Create a GitHub account, start a portfolio folder and [see what you'll make](final_project_spec.md). No public posting or topic decision today.

**Wed Jan 27.** [Mapping Activity 2: First-map challenge](guides/first_map.md) · 1 point in class.
- Read: Slocum, Ch 1, “Introduction.”
- Read: Harley, “Deconstructing the Map,” pp. 12–15.
- Optional: Crampton and Krygier, ["An Introduction to Critical Cartography"](https://acme-journal.org/index.php/acme/article/download/723/585/2396)
- Map a Baltimore neighborhood for a reader you choose. Use exactly three OpenStreetMap feature types. Choose your extent, colors and visual hierarchy.
- Use QuickOSM or the [offline Mount Vernon extract](downloads/ges383-first-map.zip). Save your layers and a style in a GeoPackage, reopen one layer and export a PNG without the basemap.
- Swap maps with a classmate. What did they notice first? Explain one design decision and name something important your map cannot show.

### Week 2: Map elements, layout, and visual hierarchy

[Week 2 readings and alternatives](READINGS.md#week-2)

**Question:** What is figure, and who becomes ground?

**Mon Feb 1.** Map elements, figure and ground, visual and intellectual hierarchy.
- Read: DBM, pp. 2–15, and Slocum, Ch 11, “Map Elements” (figures and captions).
- Read: Axis, [Visual Hierarchy](https://www.axismaps.com/guide/visual-hierarchy). Look at [Du Bois’s paired Georgia maps](guides/reading_maps.md#two-georgias). Where does the key send your eye?
- Look closely: Figure 1 in [The Ground Rent Machine](https://www.tandfonline.com/doi/full/10.1080/24694452.2024.2353172)
- [Lab 1](labs/lab01_layout_hierarchy_type.md) assigned

**Wed Feb 3.** Studio: print layouts. [The city's shape in the legend](guides/city_in_the_legend.md) and [the inverted polygon fill](guides/inverted_polygon_fill.md).
- Mapping Activity 3: Organize and rename layers. Swap two layers and show what disappears. Try moving your key into a quiet part of the page, as in the Georgia pair.
- Feb 5 is the [schedule adjustment deadline](https://registrar.umbc.edu/spring-undergraduate-academic-calendar/).

### Week 3: Typography and labeling

[Week 3 readings and alternatives](READINGS.md#week-3)

**Question:** Who gets to name a place?

**Mon Feb 8.** Type on maps: hierarchy, families, and placement.
- Read: DBM, pp. 90–95 and 109–127. Read Stephens, [Gender and the GeoWeb](https://link.springer.com/10.1007/s10708-013-9492-z), abstract. Whose names enter a basemap?
- Map Object 1 due: a map with type you love or hate

**Wed Feb 10.** Studio: rule-based labeling. Comparing OpenStreetMap and Overture place names in one neighborhood.
- Mapping Activity 4: Create and apply a type specification sheet using open-licensed fonts. Check a missing label against the source table before you call it a placement conflict. If offline, compare the City and Census names in [Lab 1’s fallback](labs/lab01_layout_hierarchy_type.md#fallback).
- Lab 1 draft critique

### Week 4: Projections

[Week 4 readings and alternatives](READINGS.md#week-4)

**Question:** Which Baltimore, from where?

**Mon Feb 15.** What every projection distorts and why it matters. Why was the city in your legend stretched?
- Read: Slocum, Ch 8 (distortion examples) and Ch 9 (projection selection).
- Lab 1 due

**Wed Feb 17.** Choosing projections for thematic maps. Coordinate reference systems in QGIS. GeoJSON and longitude and latitude.
- Mapping Activity 5: Pick a projection and compare the same outline in two coordinate systems. What would you trust each one to show?
- [Lab 2](labs/lab02_choropleths_in_series.md) assigned

---

## Part 2: Statistical and thematic mapping

### Week 5: Data for thematic maps

[Week 5 readings and alternatives](READINGS.md#week-5)

**Question:** What did the count decide before you opened the file?

**Mon Feb 22.** Enumeration units, the census and ACS, margins of error, and normalization.
- Read: Monmonier, Ch 11, and Du Bois, [“The American Negro at Paris”](http://www.webdubois.org/dbANParis.html), pp. 575–577.
- In class: read [the Georgia county pair](guides/reading_maps.md#two-georgias) as an argument about Black life. What can a count establish that a share cannot? Who addressed whom in Paris?
- Map Object 2 due: a thematic map that you think misleads

**Wed Feb 24.** Classification: equal interval, quantile, natural breaks, and standard deviation.
- Read: Slocum, Ch 5, “Data Classification.”
- Studio: join [ACS counts to Maryland tracts](data/README.md#marylandgpkg). Find an unmatched ID and distinguish a missing value from zero.
- Project clinic: [open a possible source](final_project_spec.md#proposal). Show a partner the field and geography you would map. No submission.

**Fri Feb 26.** The [mid-term project](midterm/README.md) opens at 2:30 p.m. Eastern. No class or submission. Download the [Patapsco data](downloads/ges383-patapsco.zip) for Monday. You have two weeks to make one visitor panel.

### Week 6: Color

[Week 6 readings and alternatives](READINGS.md#week-6)

**Question:** What does dark mean, and who does it fall on?

**Mon Mar 1.** Color theory. Sequential, diverging, and qualitative schemes.
- Mid-term studio: read the land-cover codes and design a palette for a visitor at Orange Grove. What does green imply about work in the valley?
- Read: DBM, pp. 130–137 and 152–159, and Maryland DNR, [“The Swinging Bridge”](https://dnr.maryland.gov/publiclands/Pages/central/PatapscoValley/Avalon/Historic-Sites.aspx).
- Inspect one sequential and one qualitative scheme in Brewer, Hatchard and Harrower, [“ColorBrewer in Print”](https://www.tandfonline.com/doi/abs/10.1559/152304003100010929). Test them against the Georgia key. Where does hue alone lose the order?
- Optional: Muth, ["Colors for race, ethnicity, and world regions"](https://www.datawrapper.de/blog/colors-for-race-ethnicity-world-regions)
- Optional: Crameri et al., ["The misuse of colour in science communication"](https://www.nature.com/articles/s41467-020-19160-7)
- Optional: Schloss et al., ["Mapping Color to Meaning in Colormap Data Visualizations"](https://ieeexplore.ieee.org/document/8454346/)

**Wed Mar 3.** Color vision deficiency and accessibility. A first interactive map with qgis2web.
- Read: Jenny and Kelso, [“Color Design for the Color Vision Impaired”](https://cartographicperspectives.org/index.php/journal/article/view/cp58-jenny-kelso).
- Mapping Activity 6: Test your park palette with Color Oracle or the QGIS color-vision preview. Name two classes you can or cannot distinguish. Use this check for the mid-term panel.
- Lab 2 draft critique

### Week 7: Counting people and things

[Week 7 readings and alternatives](READINGS.md#week-7)

**Question:** Is a person a dot?

**Mon Mar 8.** Proportional and graduated symbols.
- Read: Slocum, Ch 18 (area scaling). Trace [Du Bois’s city and rural spiral](guides/reading_maps.md#the-spiral) and compare direct labels with a size key.
- Read: Axis, [Proportional Symbols](https://www.axismaps.com/guide/proportional-symbols).
- Lab 2 due
- [Lab 3](labs/lab03_counting_people_and_things.md) assigned
- Mid-term studio: aggregate 10 m cells to 50 m with Mode in QGIS. Hold map scale and extent fixed. Trace the Patapsco with and without a reference line.

**Wed Mar 10.** Dot density and dasymetric mapping. Building footprints from GeoParquet.
- [One-page project proposal](final_project_spec.md#proposal) due
- Read: Slocum, Ch 19 (dot value and placement) and Ch 16 (one redistribution example).
- Mapping Activity 7: Render the same tract with two dot values. Which pattern would you trust a reader to interpret?
- Mid-term studio: ask a visitor to find the river and explain the crossing. Revise the panel. No additional critique grade or upload today.

**Fri Mar 12.** [Mid-term project](midterm/README.md) due on Blackboard at **2:30 p.m. Eastern**. One PDF page, no memo. No class. On-time work is eligible for [one resubmission](midterm/README.md#resubmission).

### Spring Break: March 14 to 21

No class or submission. Keep the first version of your Lab 3 maps for the critique after break.

### Week 8: Multivariate mapping

[Week 8 readings and alternatives](READINGS.md#week-8)

**Question:** Does crossing two variables explain anything?

**Mon Mar 22.** Bivariate and multivariate maps.
- Read: Slocum, Ch 22 (two-variable legends).
- Read: Stevens, ["Bivariate Choropleth Maps: A How-to Guide"](https://www.joshuastevens.net/cartography/make-a-bivariate-choropleth-map/)
- Map Object 3 due: a bivariate or multivariate map

**Wed Mar 24.** Studio: building a bivariate choropleth. Reading FlatGeobuf from a URL.
- Lab 3 draft critique
- Return to your proposal with feedback. Confirm a usable layer or switch to the [fallback route](final_project_spec.md#change-of-plan) before investing in layout.

### Week 9: Cartograms and critical cartography

[Week 9 readings and alternatives](READINGS.md#week-9)

**Question:** Who drew these lines, and what did their colors do?

**Mon Mar 29.** Cartograms and value-by-alpha maps.
- Read: Slocum, Ch 20 (contiguous area cartograms), alongside Axis, [Non-Contiguous Cartograms](https://www.axismaps.com/guide/cartograms). Which relationships survive each method?
- Lab 3 due
- [Lab 4](labs/lab04_multivariate_and_cartograms.md) assigned

**Wed Mar 31.** Maps, power, and dispossession: redlining in Baltimore.
- Explore: [Mapping Inequality, Baltimore](https://dsl.richmond.edu/panorama/redlining/map/MD/Baltimore/)
- Read: Bergmann and Morrill, ["William Wheeler Bunge: Radical Geographer (1928 to 2013)"](https://www.tandfonline.com/doi/full/10.1080/24694452.2017.1366153), Detroit discussion.
- Read: D'Ignazio, ["The Detroit Geographic Expedition and Institute"](https://civic.mit.edu/index.html%3Fp=220.html)
- Optional: Maharawal and McElroy, ["The Anti-Eviction Mapping Project"](https://www.tandfonline.com/doi/full/10.1080/24694452.2017.1365583)
- Mapping Activity 8: Recolor a Baltimore Home Owners' Loan Corporation (HOLC) map using the [Mapping Inequality data](https://dsl.richmond.edu/panorama/redlining/data). Compare your version with the original and identify whose judgment the original colors encode. No second Lab 4 page is due.
- If offline, open [the Baltimore extract](data/README.md#local-alternatives). Use the supplied fill colors first. If the area descriptions are unavailable, distinguish what you can infer from the colors from what would require reading a record.
- Apr 2 is the [last day to withdraw from individual courses](https://registrar.umbc.edu/spring-undergraduate-academic-calendar/).

### Week 10: Feminist, Black, and persuasive cartographies

[Week 10 readings and alternatives](READINGS.md#week-10)

**Question:** Who is this map accountable to, and what should it withhold?

**Mon Apr 5.** Feminist cartography and data feminism.
- Read: D'Ignazio and Klein, [Data Feminism](https://data-feminism.mitpress.mit.edu/), Introduction (seven principles) and Ch 1. Revisit Du Bois in [Figure 1 of Alderman, Inwood and Bottone](https://www.sciencedirect.com/science/article/pii/S0016718521000300).
- Read: Kelly, [“Mapping Bodies, Designing Feminist Icons”](https://www.tandfonline.com/doi/full/10.1080/2373566X.2021.1883455), abstract and one icon comparison.
- Optional: Read the rest of [“The Mapping Behind the Movement”](https://www.sciencedirect.com/science/article/pii/S0016718521000300).
- Optional: McKittrick, ["On plantations, prisons, and a black sense of place"](https://www.tandfonline.com/doi/abs/10.1080/14649365.2011.624280)
- Optional: Kwan, ["Feminist Visualization"](https://doi.org/10.1111/1467-8306.00309)
- [Project test map](final_project_spec.md#test-map): show a rough QGIS view, then change one choice. Ask a partner what changed in their reading. No upload or grade.

**Wed Apr 7.** Persuasion, emotion, and rhetoric. Copying the [web template](web_template/).
- Read: Muehlenhaus, [“If Looks Could Kill”](https://www.tandfonline.com/doi/full/10.1179/1743277412Y.0000000032), style comparison and conclusions.
- Mapping Activity 9: On the sample page, toggle the mask and rewrite its caption for a different audience. Identify one change you would make to the interaction.
- Lab 4 draft critique

---

## Part 3: Basemaps and the web

### Week 11: Terrain and basemap design

[Week 11 readings and alternatives](READINGS.md#week-11)

**Question:** Who can find their way on this basemap? Where is the light coming from?

**Mon Apr 12.** Compare [two basemaps of the same place](guides/reading_maps.md#two-bases-one-question). Keep the thematic layer fixed. Who gets a landmark?
- Read: DBM, pp. 32–44, and Quinn and Tucker, [“How geopolitical conflict shapes the mass-produced online map”](https://firstmonday.org/ojs/index.php/fm/article/download/7922/6558), customization and ambiguity sections. Return to Stephens’s abstract from Week 3.
- Lab 4 due
- [Lab 5](labs/lab05_terrain_and_basemap.md) assigned. Bring the thematic layer from your April 5 test. Choose an extent small enough to tile.
- Map Object 4 due: one basemap. Point to a naming, emphasis or omission decision and identify a reader it affects.

**Wed Apr 14.** Hillshades, contours, and hypsometric tints. Cloud Optimized GeoTIFF.
- Read: Slocum, Ch 23 (shading and tint examples). Compare Toner and Terrain in [“The Maps Underneath”](https://stamen.com/alan-mcconchie-the-maps-underneath/).
- Explore: Patterson, [Shaded Relief](http://www.shadedrelief.com/)
- Mapping Activity 10: Start a terrain specification sheet. Record where the same valley reads differently under a second light direction.

### Week 12: Scale, generalization, and tiles

[Week 12 readings and alternatives](READINGS.md#week-12)

**Question:** What disappears when you zoom out?

**Mon Apr 19.** How one map becomes many zoom levels.
- Read: Slocum, Ch 6, “Scale and Generalization.”
- Read: Axis, [Map Interaction](https://www.axismaps.com/guide/map-interaction).
- [Lab 6](labs/lab06_tiles_for_the_web.md) assigned. Plan a small test extent on a copy of Lab 5. Wait for critique before the full export.

**Wed Apr 21.** Web Mercator, zoom levels, and z/x/y tiles. Raster tiles from a QGIS project.
- Read: QGIS documentation, ["Generate XYZ tiles"](https://docs.qgis.org/4.4/en/docs/user_manual/processing_algs/qgis/rastertools.html)
- Lab 5 draft critique. Compare the basemap alone and with the project layer. Start your print layout from this overlay.

### Week 13: Vector tiles and publishing

[Week 13 readings and alternatives](READINGS.md#week-13)

**Question:** Who owns the basemap?

**Mon Apr 26.** Vector tiles, PMTiles, and MapLibre styles.
- Read: QGIS documentation, ["Write vector tiles"](https://docs.qgis.org/4.4/en/docs/user_manual/processing_algs/qgis/vectortiles.html)
- Read: Protomaps, ["PMTiles Concepts"](https://docs.protomaps.com/pmtiles/)
- Lab 5 due

**Wed Apr 28.** Publishing on GitHub Pages with MapLibre.
- Read: Thatcher, O’Sullivan and Mahmoudi, [“Data Colonialism through Accumulation by Dispossession”](https://journals.sagepub.com/doi/full/10.1177/0263775816633195), opening argument and conclusion.
- Read: OpenStreetMap Foundation, [Tile Usage Policy](https://operations.osmfoundation.org/policies/tiles/), summary and offline use. Trace the work behind one feature and distinguish data rights from tile service access.
- Lab 6, Part A draft critique: test the page at two scales with a partner. Private local sites are welcome.

### Week 14: Studio and peer review

[Week 14 readings and alternatives](READINGS.md#week-14)

**Question:** What will your map do in the world?

**Mon May 3.** [Project draft and peer review](final_project_spec.md#draft-and-peer-review).
- Submit Lab 6, including the working web map. Submit your print draft and point to the same web map. No second web build.
- Exchange one written reading of the pair in class. Try hiding the subject. What does the base alone suggest? Record a revision decision by the end of the meeting.

**Wed May 5.** Final project studio and portfolio workshop. Last class meeting.
- Test the revision with a new reader. Check credits, links, descriptions and the two revised lab selections. No new lab.

### Finals: map gallery

The [undergraduate calendar](https://registrar.umbc.edu/spring-undergraduate-academic-calendar/) puts exams on May 11 to 17. Our exact [Registrar's slot](https://registrar.umbc.edu/calendars/final-exams/) will be announced on Blackboard. Submit the [portfolio](final_project_spec.md#final-maps-and-portfolio) there at the start of our slot. Be ready to show the two versions and one change you made after critique. No slides or paid printing.
