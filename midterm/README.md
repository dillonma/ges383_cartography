# Mid-term project: What can a park map show?

**Patapsco Valley State Park · 5 course points · One page in QGIS**

Opens **Friday, February 26 at 2:30 p.m.** Submit one PDF on Blackboard by **Friday, March 12 at 2:30 p.m. Eastern**. There’s no Friday meeting. We’ll make the map in four March studios.

[Download the Patapsco data (ZIP)](../downloads/ges383-patapsco.zip) · [Source notes and class codes](READ_ME.txt) · [Rubric](#mid-term-rubric) · [Schedule](../SCHEDULE.md#due-dates)

## A visitor stops at Orange Grove

Imagine a visitor looking out from the Swinging Bridge. They can see the river. Can they find it on your land-cover map? Can they tell why people once needed to cross it to get to work?

Design an interpretive panel for that visitor. Show the stretch of the Patapsco between Orange Grove and Avalon, Maryland. Make **two maps of the same place in 2021**, one with 10-meter cells and one with 50-meter cells. A visitor should be able to point to something the coarser grid makes harder to see.

Read the short section on [the Swinging Bridge in Maryland DNR’s account of the historic sites](https://dnr.maryland.gov/publiclands/Pages/central/PatapscoValley/Avalon/Historic-Sites.aspx). What would someone miss if every green patch on your map meant “untouched nature”? Give a particular group of people and their work a place on the panel. Distinguish earlier crossings from the bridge a visitor sees today.

## Make the map in QGIS 4.4.0

1. **Read the pixels.** Unzip the data. In a new project, add `patapsco_10m.tif` first and check that the project uses EPSG:26985 (meters). Use Identify Features on several cells. Look up the numbers in [the codebook](READ_ME.txt). A larger number does not mean more of anything.
2. **Choose the colors.** In Layer Properties → Symbology, choose [Paletted/Unique values](https://docs.qgis.org/4.4/en/docs/user_manual/working_with_raster/raster_properties.html), band 1, then Classify. Replace numeric labels with land-cover names. Use a qualitative palette and nearest-neighbor display for the raster. Check contrast in grayscale or a color-vision preview. Use lightness, labels or outlines to carry a distinction color alone might lose.
3. **Make the second grid.** Search the Processing Toolbox for GDAL’s [Warp (reproject)](https://docs.qgis.org/4.4/en/docs/user_manual/processing_algs/gdal/rasterprojections.html). Use the 10 m layer as input. Set target CRS to **EPSG:26985**, resampling to **Mode** and output resolution to **50**. Under Advanced, calculate the output extent from the 10 m layer. Save as a new GeoTIFF. Each 5 × 5 block takes its most common class. Never average these codes: the result could name a class that was never there.
4. **Check before designing.** Layer Properties → Information should show 600 × 450 cells for the original and 120 × 90 for the new file, with the same outer edges. Check against `check_50m.tif`. If Warp fails, use that file for full credit and identify it in your credit line. Keep the same label and color for each code in both maps, even if a class drops out.
5. **Find the river.** Look at the rasters alone. Now add `river.geojson` and `crossings.geojson`. Label the points using `name`. Where does the line go through cells you would not have called water? Try the line on and off. If you keep it, distinguish it from the water class in the key and use it the same way in both frames. It traces a course, not a width.
6. **Hold the comparison still.** Save two map themes in the Layers panel, one for each raster with the same overlays. In Print Layout, make a map frame and duplicate it. In each frame’s Item Properties, choose Follow map theme and select the appropriate theme. Keep the frame sizes, extent, scale and orientation identical. Label the cell sizes. Check the exported PDF at reading size: can someone follow the comparison without you?

## Fallback

If GDAL Warp is unavailable, use `check_50m.tif` from the [Patapsco ZIP](../downloads/ges383-patapsco.zip) for full credit. Identify it in the credit block. Check one 5 × 5 block of the fine grid against its coarse cell and explain why the most frequent category, rather than the mean of the codes, is meaningful. Style both grids yourself. No online basemap is needed.

If the history page is unavailable, use this source note: earlier suspension footbridges let Orange Grove residents cross the Patapsco to work in the flour mill on the Baltimore County side. The mill burned in 1905. Credit [Maryland DNR, “The Swinging Bridge”](https://dnr.maryland.gov/publiclands/Pages/central/PatapscoValley/Avalon/Historic-Sites.aspx). Do not date the present bridge from this account.

## What goes on the page

- **A title and paired maps.** Show the Swinging Bridge and Thomas Viaduct, a shared key and a scale bar. Use an open-licensed typeface. A landscape letter or A4 page is enough.
- **A visitor caption, 60 to 100 words total.** Point to a specific bend, clearing or crossing. Explain what the larger cells do there in ordinary language. Connect the crossing to a documented part of working life at Orange Grove. Make one design choice that helps a visitor notice that history.
- **A short credit block.** Include your name, year of land cover, the 5 × 5 mode method and the [WorldCover credit](READ_ME.txt). Credit Maryland DNR for the history, the two point sources and Census TIGER/Line if shown. Label this a student interpretation, not a trail guide. The study window includes land outside the park. The points are approximate and say nothing about access or safety.

Submit **one page only**. No lab memo, separate critique submission, field visit or public posting. This project is independent of the [March 10 final-project proposal](../final_project_spec.md#proposal). You can reuse a comparison technique without choosing a park for the final.

## Resubmission

If you submitted on time, you may resubmit the one-page PDF **once, within one week of return**. The two scores out of five are averaged. If feedback arrives before March 22, the week starts March 22. Nothing is due over spring break. See the [syllabus](../SYLLABUS.md#submitting-and-revising-work).

## Studio dates

| Meeting | Work on the panel |
|:--|:--|
| Mon Mar 1 | Read the land-cover codes, choose a palette and decide what a visitor should notice first. |
| Wed Mar 3 | Use Activity 6 to test two colors. Keep the Lab 2 draft critique. |
| Mon Mar 8 | Make the 50 m grid and match the frames. Lab 2 is due and Lab 3 begins. |
| Wed Mar 10 | After the proposal is in, ask a reader to find the river and say what changed. Revise one label or symbol. No extra upload. |

## Mid-term rubric

Each row earns **1** for clear evidence, **0.5** for partial evidence or **0** if missing or misleading. The five rows add directly to your course score.

| Check | What earns the point |
|:--|:--|
| Raster method | Correct categories, 10 m and 50 m grids, and an accurate explanation of mode. |
| Fair comparison | Matched frames, symbols and dates let a visitor isolate the effect of cell size. |
| Visitor design | A legible key, scale, two labeled crossings and contrast beyond hue let a reader use the panel. |
| Reading the landscape | A place-specific observation about the grid and a sourced account of work at the crossing inform the design. |
| Craft and care | The page opens at reading size, credits its sources and separates the study window, reference features and land cover from claims about park access. |
