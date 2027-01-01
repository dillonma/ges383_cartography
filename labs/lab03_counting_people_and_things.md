# Lab 3: Counting people and things

[Lab rubric](README.md#lab-rubric) · [Data](../data/README.md#marylandgpkg) · [Schedule](../SCHEDULE.md#week-7-counting-people-and-things)

**Assigned** Mon Mar 8 · **Critique** Wed Mar 24 · **Due** Mon Mar 29

Where does a dot put a household? Compare three views of **one count** in a small group of adjoining Baltimore tracts. Use the Lab 2 joined layer and `rented` (renter-occupied housing units), or another documented count. Do not map a percentage as a number of dots.

## Make the comparison

1. **Proportional symbols:** Scale circle area to the count. Compare two known counts against the size key and check overlap in the densest area.
2. **Dot density:** Try two dot values using the same tract totals. Choose one for the layout. Calculate a whole-number dot count for each tract, for example `round("rented" / 10.0)` for one dot per ten rented units. Place that many random points within each tract. Label what one dot stands for and explain that locations are simulated. Save the point output so your layout doesn't change every time it redraws.
3. **Dasymetric view:** Download a small selection of Overture building footprints with GeoParquet Downloader, or use a local extract of OpenStreetMap buildings from Lab 1. Work in a projected CRS. Intersect eligible footprints with the tracts, then dissolve by tract ID. Join the original count once to each resulting multipart area. Redistribute the same number of dots per tract inside eligible areas, using the same dot value as in view two.

If a tract has a positive count and no eligible footprint, mark it as unallocated and report the count. Never assign the full tract total to each building. For one tract, show count, dot value, dots drawn and rounding difference. Flag any unallocated total separately. A roof is not evidence of a renter.

## Studio: where does the eye stop?

Trace [Du Bois’s spiral](../guides/reading_maps.md#the-spiral) before reading the numbers. Try its combination of a strong accent and a number placed beside the mark on one circle. Ask which comparison the reader remembers and which they can verify. Keep area proportional. A spiral is not a fourth required map or a way to locate households.

## Fallback

If GeoParquet or OSM fails, use `03/footprints.gpkg` in the [local GIS kit](../downloads/ges383-fallbacks.zip). Filter your joined tract layer with the following expression. Use the same subset for all three panels, then intersect, dissolve and rejoin as above.

```text
"GEOID" IN ('24510040100','24510040200','24510110100','24510110200')
```

Credit [Open Baltimore, Buildings Footprint](https://data.baltimorecity.gov/maps/buildings-footprint). The City warns that comprehensive review is dated. Treat these outlines as a historical proxy, not evidence that a building still stands or contains housing. If you lack a saved join, start with [Lab 2’s alternate inputs](lab02_choropleths_in_series.md#fallback).

## Critique and submission

**Bring:** The circles, unconstrained dots and a footprint test for one tract. Ask a reader what they think a dot locates.

**Submit:** One page with three panels at a shared extent and scale, keys and a short caption with your check, plus [one memo](README.md#what-to-bring-and-submit). Use a sufficiently large page or a smaller study area if the dots merge.

## Three method checks

1. Symbol area, not radius, is proportional to the count and the key gives reference values.
2. The dot unit, rounding and simulated placement are explained and checked against a tract total.
3. Footprints constrain placement without duplicating or silently dropping counts. Exceptions are visible.

**Memo prompt:** Name a location where the constrained map looks more believable. What assumption about buildings, occupancy or households makes it look that way? Whose housing might that assumption erase?

**For later:** Save one warning about false precision for your [April 5 map test](../final_project_spec.md#test-map). Your project does not need dots.
