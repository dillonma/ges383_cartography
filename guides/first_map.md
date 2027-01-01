# Activity 2: First-map challenge

Wednesday, January 27 · QGIS 4.4.0 · 1 point in class

**Make a map of a Baltimore neighborhood using exactly three OpenStreetMap feature types.** Choose a reader and a question. For example, where might someone waiting for a bus find a place to sit? Decide what deserves the most attention and what you can leave out.

[Download the offline Mount Vernon kit](../downloads/ges383-first-map.zip) before class. It includes these instructions and six kinds of OpenStreetMap features.

## Choose three things to show

Count kinds of places or objects, not individual records or geometry types. A hundred benches count as one type. Benches and bus stops count as two, even though both can be points. You can use streets, building footprints and parks, or choose a different combination.

1. **Frame the neighborhood.** Open a blank QGIS project. Use an XYZ basemap to find a few blocks. Choose the extent yourself. You do not need a neighborhood boundary.
2. **Get three types.** In [QuickOSM](https://quickosm.github.io/QuickOSM/user-guide/end-user/), run one query at a time over the same canvas extent. For parks, enter `leisure` under **Key** and `park` under **Value**. Other examples: `highway=residential`, `highway=bus_stop` and `amenity=bench`. For building footprints, use `building` with the value blank and keep the polygons. Inspect a record. If a query returns nothing, check your extent and tags before drawing conclusions.
3. **Keep the data.** Right-click each layer and choose **Export > Save Features As…**. Save all three in `first-map.gpkg`, each with a different layer name. Add layers to the file without replacing the whole GeoPackage. Work from the saved layers, not the temporary copies.

## Make and export the map

1. **Turn off the basemap** and any extra layers. Make sure all three types are visible. Choose your colors, sizes and drawing order. Which feature should your reader notice first? Try reversing the emphasis.
2. **Check your work.** Save one style to the GeoPackage through **Layer Properties > Style > Save Style**. Save the project. Reopen one layer from the GeoPackage in the QGIS Browser and check a feature and its style. Load the saved style if needed. Keep only one copy visible.
3. **Export one PNG.** Use **Project > Import/Export > Export Map to Image…**. Include this credit on the image or beside it when you share: © OpenStreetMap contributors, [openstreetmap.org/copyright](https://www.openstreetmap.org/copyright). No print layout is required.

## Let your reader go first

Swap images with a classmate without explaining your map. Ask, **“What did you notice first? What would you use this map for?”** Then explain one design decision and name something important about the neighborhood that your map cannot communicate. Who would need to know it?

For instance, a bench near a bus stop tells you little about whether someone can rest there undisturbed. Did your selection, the way you drew the map or a gap in the records limit what your reader could learn? What evidence would help you tell?

Show your attempt (0.5) and one observation (0.5) in class, or post them on Blackboard by the end of the meeting. A screenshot, sketch or accessible equivalent works. A failed attempt with a thoughtful observation can earn the full point. No memo or separate deadline. Keep the image for comparison when [Lab 1](../labs/lab01_layout_hierarchy_type.md) starts February 1.

## Fallback

If QuickOSM or the tiles fail, unzip the [Mount Vernon kit](../downloads/ges383-first-map.zip). Open any three GeoJSON files in QGIS: streets, buildings, parks, crossings, bus stops or benches. Zoom to the layers and choose your frame. Start at **Keep the data** above. The export, exchange, credit and scoring stay the same.

This is a small extract around Mount Vernon, not a neighborhood boundary or a complete inventory. See `START.txt` for the selection rules and [OpenStreetMap data license](https://www.openstreetmap.org/copyright).
