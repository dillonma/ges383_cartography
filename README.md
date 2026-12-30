# GES 383: Statistical and Thematic Cartography

**Spring 2027 · University of Maryland, Baltimore County · Dillon Mahmoudi**

[Monday lecture and Wednesday lab, 2:30 to 5:00 p.m.](https://umbc.edu/academics/courses/ges-383/) · Sondheim 007

[Syllabus](SYLLABUS.md) · [Class schedule and readings](SCHEDULE.md) · [Six labs and rubric](labs/README.md) · [Final project](final_project_spec.md)

Make a map of Baltimore City and County. Now shade everything outside the city. The numbers haven't changed. Does the map still tell the same story?

![Tract map of Baltimore City and County. A band of darker tracts crosses the northwest city line. Only the boundary entry in the legend takes the shape of the city.](guides/img/legend_city_outline.png)

## Start here

Read the [syllabus](SYLLABUS.md), then open [Week 1](SCHEDULE.md#week-1-what-is-a-map). Bring a map you want someone else to see. We'll open the [Baltimore demo](data/README.md) in QGIS and compare the two layouts.

## How the course fits together

- **Weeks 1 to 4:** Make a neighborhood reference map. Learn to direct attention with type, scale, an outline and a mask.
- **Weeks 5 to 10:** Test what a change in classification, visual weight or geographic unit does to a claim. Propose your own question before break and try one rough map in April.
- **Weeks 11 to 14:** Design a basemap for that question in Lab 5. Tile it and make the working web version in Lab 6. Revise the print and web versions for the gallery.

The [two Baltimore layouts](course_outline.md) show what we mean by a cartographic argument. Your final project can be about a different place. Submit work and receive feedback through Blackboard. Public posting is optional.

## Working files

- [`guides/`](guides/): step-by-step techniques
  - [The city's shape in the legend](guides/city_in_the_legend.md)
  - [Highlighting with an inverted polygon fill](guides/inverted_polygon_fill.md)
- [Data and field guide](data/README.md): Baltimore demo, Maryland tract polygons and ACS tables for Labs 2 to 4
- [`styles/`](styles/): legend shapes and mask fills to import into QGIS
- [`web_template/`](web_template/): a MapLibre page to copy for your first web map
- [`data_prep/`](data_prep/): scripts that rebuild the data, project, and figures

## Four questions for every map

1. Who or what was counted, by whom, and who is missing?
2. What does dark mean here, and who does it fall on?
3. What is outside the outline?
4. Who owns the data, the tiles, and the software underneath this map?

## Software

Use [QGIS 4.4](https://qgis.org/download/). Sondheim 007 and 001 have 4.4.0. See [software and readings](SYLLABUS.md#software-and-readings) for setup and the private portfolio option.

## Download the course files

Choose Code > Download ZIP on this page, then unzip the folder before you open anything in QGIS. If you know Git, clone the repository instead.

## License

Course materials are © Dillon Mahmoudi, available under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Code is also available under the MIT License. Data and readings keep their own terms; see [`data/README.md`](data/README.md).
