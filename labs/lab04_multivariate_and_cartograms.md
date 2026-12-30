# Lab 4: Multivariate maps and cartograms

[Lab rubric](README.md#lab-rubric) · [Data](../data/README.md#marylandgpkg) · [Week 9](../SCHEDULE.md#week-9-cartograms-and-critical-cartography)

**Assigned** Mon Mar 29 · **Critique** Wed Apr 7 · **Due** Mon Apr 12

A transit coalition asks where a high share of renting and a high share of households without a vehicle occur in the same tracts. Does the answer look different if each household, rather than each square kilometer, gets the same amount of space?

## Make the comparison

1. From your Lab 2 join, select Baltimore City and Baltimore County. Calculate both [shares](../data/README.md#marylandgpkg). Keep the two denominators explicit. Set aside tracts with no households and tell the reader why. Use the same eligible tracts for both panels.
2. Make a bivariate choropleth with Bivariate Renderer, or combine two three-class fields with rule-based styling. Record all breaks. Build a 3 × 3 key with labeled axes, units and plain-language corners. Ask a reader to decode a tract you choose. Do the two percentages describe the same households?
3. On a projected copy, make a continuous cartogram with [cartogram3](https://plugins.qgis.org/plugins/cartogram3/). Resize by **households**, not by a share. Keep the same nine color assignments. Label a few stable reference places in both panels. State what area represents and omit a conventional distance scale on the cartogram.

Compare the area change for one tract with its household count. If a full-region run fails, use a smaller, contiguous group for both maps and explain the scope. Keep the original geography intact.

The March 31 [HOLC exercise](../SCHEDULE.md#week-9-cartograms-and-critical-cartography) is separate in-class practice. No extra redlining layout is due. Think about whose judgment a red “high-high” class might appear to express.

**Bring:** A keyed bivariate map and a cartogram test. Ask someone to identify a high-share, low-share combination without coaching.

**Submit:** One page with both panels, the shared key and a caption, plus [one memo](README.md#what-to-bring-and-submit).

## Three method checks

1. Both measures use defensible denominators, matching units of geography and consistent exclusions.
2. A reader can recover a tract's two classes using the key, breaks and axis directions.
3. The cartogram weights area by a count, holds color assignments still and gives a traceable example of a change.

**Memo prompt:** Name one tract that becomes more prominent. What can you say about that tract but not about a particular renter's access to a car? What evidence would you need to say more? Explain one choice about color in light of the HOLC exercise.

**For later:** Decide whether a reader of your own project needs a second variable. If it adds confusion rather than insight, leave it out.
