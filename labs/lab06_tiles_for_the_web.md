# Lab 6: Tiles for the web

[Lab rubric](README.md#lab-rubric) · [Starter and tile instructions](../web_template/README.md) · [May 3 project review](../final_project_spec.md#draft-and-peer-review)

**Assigned** Mon Apr 19 · **Part A critique** Wed Apr 28 · **Due** Mon May 3

Make the working web version of your project from [Lab 5](lab05_terrain_and_basemap.md). A reader should be able to do something specific, such as inspect uncertainty, compare a count with a share or turn a boundary on and off. Panning alone isn't the task.

## Part A: A small, working raster map

1. On April 19 choose a small test area. After the April 21 critique, export from a copy of the Base theme with your own permitted source layers. Hide the subject and any third-party web tiles. Do not repackage someone else's tile service.
2. Run [Generate XYZ tiles (Directory)](https://docs.qgis.org/4.4/en/docs/user_manual/processing_algs/qgis/rastertools.html) with 256-pixel tiles. Choose three consecutive zooms that fit your area. Test one level first, then check file count and disk space before extending coverage. Record extent, zooms, file count and total size.
3. Follow the [starter instructions](../web_template/README.md#add-your-xyz-basemap). Add the tiles beneath a separate, safe thematic layer. Change the geography, title, data fields, key, credits and interaction. Check two known values against QGIS. No Baltimore demo fields or mask should remain unless they fit your question.

**Bring April 28:** A locally served or hosted page and a question for a reader. Try two zooms. Ask the reader to find a place, use the interaction and report one value. Note the first failure.

## Part B: What changes with vector tiles?

Export just the vector context for that small area with [QGIS2VectorTiles](https://gallpeters.github.io/QGIS2VectorTiles/). Inspect its PMTiles archive in the generated viewer. Compare one label, line or polygon with the raster version at the same zoom. A hillshade raster does not become a vector layer. Note what the style must redraw.

## Studio: follow a missing name

Return to [your basemap test](../guides/reading_maps.md#two-bases-one-question). Pick one name or line that changes at a zoom threshold. Check the input, QGIS styling, PNG and vector attributes. Can a reader restyle it, or would you need to regenerate the tiles? In the existing memo, connect the result to the [difference between contributing data and running a service](../READINGS.md#week-13).

## Fallback

- **No plugin or hosting:** Use QGIS’s [Write vector tiles (MBTiles)](https://docs.qgis.org/4.4/en/docs/user_manual/processing_algs/qgis/vectortiles.html) and open the archive as a vector tile layer in QGIS. Use XYZ for the web page. No public hosting is required.
- **Both vector exporters blocked:** In the [local GIS kit](../downloads/ges383-fallbacks.zip), add `06/roads.mbtiles` as vector tiles. Make a small matching raster test from `01/roads.gpkg` near longitude −76.617, latitude 39.298, zoom 12, 13 or 14. Compare the same line at the same zoom. Credit this Part B test separately. It does not replace Part A.
- **No internet or CDN:** Extract the [offline web starter](../downloads/ges383-offline-web.zip). Keep `lib` and both licenses, start the local server in `START.txt` and follow the [XYZ instructions](../web_template/README.md#add-your-xyz-basemap). Move your edited data, styles and tiles into that copy. The starter alone has no XYZ tiles. Test with the network off.
- **No WebGL or permission to run a local server:** Save the launch error and check your tiles in QGIS. Bring the folder to studio for a test on another machine. A screenshot alone cannot test the interaction.

**Keep the version that works.** A working XYZ page plus the vector comparison can earn full credit. You do not have to host both versions. If [PMTiles hosting](https://docs.protomaps.com/pmtiles/cloud-storage) fails, document the test and use XYZ. Private submission is equivalent to public hosting.

## Submit once and reuse

- **Lab 6 on Blackboard:** One working URL or private site ZIP with a launch note, plus a PDF showing the page at three labeled zooms, one vector comparison detail and [one memo](README.md#what-to-bring-and-submit). Put settings and test results in captions or the memo.
- **Project draft on Blackboard:** Your print draft and a reference to that same Lab 6 page. Do the [written exchange in class](../final_project_spec.md#draft-and-peer-review). No extra site, project memo or polished portfolio is due May 3.

## Three method checks

1. A bounded XYZ export has recorded settings, file count and size. The subject isn't baked into the base.
2. A vector test compares the same area at a matched zoom, explains one rendering difference and justifies the delivery choice.
3. The page draws your tiles, the independent thematic layer and a meaningful interaction. Two values or categories agree with QGIS across the tested views.

**Memo prompt:** Trace one feature from the people who made the data through your software and hosting to the reader. Whose labor is easy to miss? What breaks if one dependency disappears, and what could you provide instead?

**For the gallery:** Revise this page from the May 3 reading. Lab 6 assesses the build and test. The [final rubric](../final_project_spec.md#final-rubric) assesses what the revised pair lets a reader understand.
