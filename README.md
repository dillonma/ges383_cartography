# GES 383: Statistical and Thematic Cartography

**Spring 2027 · University of Maryland, Baltimore County · Dillon Mahmoudi**

[Monday lecture and Wednesday lab, 2:30 to 5:00 p.m.](https://umbc.edu/academics/courses/ges-383/) · Sondheim 007

[Course website](https://dillonma.github.io/ges383_cartography/) · [Syllabus](SYLLABUS.md) · [Class schedule and readings](SCHEDULE.md) · [Six labs and rubric](labs/README.md) · [Mid-term project](midterm/README.md) · [Final project](final_project_spec.md)

Make a map of Baltimore City and County. Now shade everything outside the city. The numbers haven't changed. Does the map still tell the same story?

![Tract map of Baltimore City and County. A band of darker tracts crosses the northwest city line. Only the boundary entry in the legend takes the shape of the city.](guides/img/legend_city_outline.png)

## Start here

Read the [syllabus](SYLLABUS.md), then open [Week 1](SCHEDULE.md#week-1-what-is-a-map). On Monday, bring a map you want someone else to see and compare the two [Baltimore layouts](data/README.md). On Wednesday, take the [first-map challenge](guides/first_map.md): map a neighborhood in QGIS with exactly three OpenStreetMap feature types.

## How the course fits together

- **Weeks 1 to 4:** Make a neighborhood reference map. Learn to direct attention with type, scale, an outline and a mask.
- **Weeks 5 to 10:** Test what a change in classification, visual weight or geographic unit does to a claim. Propose your own question before break and try one rough map in April.
  - **Mid-term project, Feb 26 to Mar 12:** [Make a park panel for Patapsco Valley](midterm/README.md). Can a visitor find the river, and the history of work at Orange Grove, on a land-cover map?
- **Weeks 11 to 14:** Design a basemap for that question in Lab 5. Tile it and make the working web version in Lab 6. Revise the print and web versions for the gallery.

The [two Baltimore layouts](course_outline.md) show what we mean by a cartographic argument. Your final project can be about a different place. Submit work and receive feedback through Blackboard. Public posting is optional.

## Working files

- [Complete reading list](READINGS.md): assigned selections and open alternatives by meeting
- [Reading a map before making one](guides/reading_maps.md): two Du Bois plates and a test of competing basemaps
- [Local GIS kit](downloads/ges383-fallbacks.zip) and [offline web starter](downloads/ges383-offline-web.zip): follow each [lab’s fallback instructions](labs/README.md#if-a-tool-or-service-fails)

- [`guides/`](guides/): step-by-step techniques
  - [The city's shape in the legend](guides/city_in_the_legend.md)
  - [Highlighting with an inverted polygon fill](guides/inverted_polygon_fill.md)
- [Data and field guide](data/README.md): Baltimore demo, Maryland tract polygons and ACS tables for Labs 2 to 4
- [Patapsco data (ZIP)](downloads/ges383-patapsco.zip): separate mid-term download with land cover, river, crossings and credits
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

Download the [studio kit](downloads/ges383-studio.zip) or just the [web starter](downloads/ges383-web.zip). Unzip the folder before you open anything in QGIS. If you know Git, clone the repository instead.

## Course website

The [GES 383 website](https://dillonma.github.io/ges383_cartography/) follows [GES 486](https://dillonma.github.io/ges486_advgis/). GitHub Pages publishes the contents of `/docs` on `main`. Rebuild the site before pushing material you want students to see. The [release checklist](FLOWS.md) covers previews and publication.

Edit the Markdown files linked here, not their HTML copies. The homepage and downloads page use `index.qmd` and `resources/index.qmd`. Update `_variables.yml` and the schedule, syllabus, lab dates and project calendar together when the term changes. Check the final gallery time on Blackboard.

Run `python tools/build.py` with Python 3.10+ and [Quarto](https://quarto.org/docs/get-started/) on PATH (tested with 1.9.38). It stages a student-only file list, builds the studio and web ZIPs, checks and copies the Patapsco ZIP, renders and checks local links and fragments, and refreshes `docs/`. Serve the result with `python -m http.server 8000 --directory docs --bind 127.0.0.1`. Commit source, downloads and rendered files together. Rebuilding the homepage geography alone uses `data_prep/build_home.py` with the Python distributed with QGIS. See the [field guide](data/README.md) for the other data scripts.

Keep teaching notes, answer keys, grades and submissions out of this repository, including branches, archives and history. The course site and student portfolios are separate decisions. No student has to use public hosting.

## License

Course materials are © Dillon Mahmoudi, available under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Code is also available under the MIT License. Data and readings keep their own terms; see [`data/README.md`](data/README.md).
