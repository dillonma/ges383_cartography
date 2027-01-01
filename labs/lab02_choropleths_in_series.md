# Lab 2: Choropleths in series

[Lab rubric](README.md#lab-rubric) · [Data and field guide](../data/README.md#marylandgpkg) · [Baltimore comparison](../course_outline.md)

**Assigned** Wed Feb 17 · **Critique** Wed Mar 3 · **Due** Mon Mar 8

How can a tract become “high” on one map and “middle” on another without anyone moving? Hold the data constant. Change one thing at a time.

## Page 1: One measure, three classifications

Load both layers from [maryland.gpkg](../data/maryland.gpkg). Join the ACS table to the Maryland polygons using the text tract ID. Keep unmatched features while you check the join. Compare unique IDs, unmatched polygons and unmatched table rows. Inspect one exception before deciding what to do. Save the joined layer for Labs 3 and 4.

Map renter-occupied units as a share of occupied units, or households with no vehicle available as a share of households. Use the [field guide](../data/README.md#marylandgpkg) to handle zero denominators. Choose a suitable state projection. Keep the same measure, extent, sequential ramp and number of classes. Vary only the breaks: equal interval, quantiles and natural breaks. Each panel needs its own numeric key. Include a distinct no-data symbol.

Find a tract that changes class. Report its value and the breaks behind the change. Check a published count and its margin of error for that tract. A count's margin of error is not the margin of error for a percentage.

## Page 2: One classification, two frames

Use `tracts` and `city_legal` in [baltimore.gpkg](../data/README.md). Map `pct_black` for the city and county. Name the ACS race category as published. Show a tract estimate and its `pct_black_moe` in percentage points. Distinguish a zero from an undefined share.

Keep class swatches rectangular. Use [the city's shape](../guides/city_in_the_legend.md) only for the boundary. Duplicate the map frame. Apply an [inverted polygon fill](../guides/inverted_polygon_fill.md) to just one view. Use separate map themes or lock styles so the first view stays unchanged. Keep data, breaks, scale and extent identical. Tell readers how to read colors under the gray.

## Studio: what can a pair show?

Read [Du Bois’s Georgia pair](../guides/reading_maps.md#two-georgias) from one year to the next. Those colors encode counts. What claim would change if you called them percentages? In a scratch layout offset your Baltimore frames diagonally and anchor each with a direct heading. Try one shared key. Have a partner find the same tract twice, then choose between this and a level pair. Retain your accessible sequential ramp. Georgia compares dates; Baltimore compares framing, not population change.

## Fallback

If the Maryland GeoPackage will not open, extract folder `02` of the [local GIS kit](../downloads/ges383-fallbacks.zip). Add `md_tracts.fgb` and drag `acs_counts.csv` into QGIS with its `.csvt` alongside it. Check that `GEOID` and `geoid` are text and the eight measures are numeric, then [do both join checks](../data/README.md#join-once-and-keep-the-result). Save your own joined copy. Page 2 uses the separate `baltimore.gpkg` in the [studio kit](../downloads/ges383-studio.zip).

## Critique and submission

**Bring:** All three classifications and at least the unmasked city/county frame. Ask a partner to locate the same tract across the classifications.

**Submit:** Two pages of maps and [one memo](README.md#what-to-bring-and-submit). Include the join checks and one comparison of estimates and uncertainty in captions or prose.

## Three method checks

1. The join is audited, the denominator is correct and undefined shares are not zeros.
2. Three classifications isolate the effect of breaks and make a tract-level change verifiable. The uncertainty has the correct units.
3. Matched city/county views isolate the mask; the outline key and note on shaded colors make the difference interpretable.

**Memo prompt:** Which version would you bring to a regional housing meeting, and which to a city agency? Point to a tract each reader could misread. Explain the choice of projection and what dark means on these maps.

**For later:** Take a tested comparison into the [March 10 proposal](../final_project_spec.md#proposal). You may switch places or datasets.
