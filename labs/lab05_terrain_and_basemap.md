# Lab 5: Terrain and your project basemap

[Lab rubric](README.md#lab-rubric) · [Project test map](../final_project_spec.md#test-map) · [Lab 6](lab06_tiles_for_the_web.md)

**Assigned** Mon Apr 12 · **Critique** Wed Apr 21 · **Due** Mon Apr 26

Bring your April 5 thematic layer. Design the context a reader needs to interpret it. A transit rider and a watershed planner could need different maps of the very same block. Decide what your reader needs to locate and what competes with that task.

## Make the basemap

1. Set the project extent and choose two reading scales. Use a modest area for the tile test. Load a window of elevation from [USGS 3DEP](https://www.usgs.gov/faqs/what-types-elevation-datasets-are-available-what-formats-do-they-come-and-where-can-i-download) or another credited elevation source. Use a projected copy and check horizontal and vertical units.
2. Compare hillshades at azimuths 315°, 337.5° and 45° on the same valley. Keep altitude and vertical exaggeration fixed. Check against contours or a stream. Try a tint. On the Activity 10 sheet, record the source, resolution, units, settings, contour interval and one observation per thumbnail.
3. Generalize context such as water, roads, transit and place labels. Save a **Base** theme with only your context and a **Print** theme with your own thematic data above it. Test at both scales. If terrain hides the pattern or suggests a false explanation, omit it from the final base. The sheet still demonstrates the technique.

If the project is outside the US, largely flat or entirely regional, do the terrain test on a separate small US sample. Use the actual project geography for your two layouts. If your subject layer is not ready, use a safe placeholder over the right extent and arrange a data check before Lab 6.

**Bring:** The basemap with and without your overlay. Ask a partner to find a place and describe the main pattern. Note the first label or feature that distracts them.

**Submit:** Two matched views (base alone and base with your theme), the terrain sheet with three small tests and [one memo](README.md#what-to-bring-and-submit). The pair may share a page if legible. The overlay is a test, not a separately scored final map.

## Three method checks

1. Elevation source, resolution, units and terrain settings make the lighting comparison reproducible.
2. A feature on the ground or a contour check supports the decision to keep, change or remove the terrain.
3. Two scale-dependent choices are identifiable. Base and thematic content can be separated for export without losing needed context.

**Memo prompt:** Who can orient themselves using the labels and landmarks you kept? Name something you dropped and who might miss it. Explain what a reader saw under different lighting or after you removed the relief.

**For the project:** Save the overlay layout as the start of your print draft. Copy the project for Lab 6. Export **only** the basemap as tiles; the subject must remain an independent interactive layer. Do not wait for the Lab 5 grade to start your small test.
