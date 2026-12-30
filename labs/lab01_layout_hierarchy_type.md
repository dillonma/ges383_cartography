# Lab 1: Layout, hierarchy and type

[Lab rubric](README.md#lab-rubric) · [Week 2](../SCHEDULE.md#week-2-map-elements-layout-and-visual-hierarchy) · [Project](../final_project_spec.md)

**Assigned** Mon Feb 1 · **Critique** Wed Feb 10 · **Due** Mon Feb 15

Make a one-page reference map of a Baltimore neighborhood for someone with a reason to cross its edge. Think of a caregiver walking to a school, a rider changing buses or someone trying to find a public meeting. What should they see first, second and third?

## Make the map

Use QuickOSM to get streets, buildings, parks or water for your neighborhood plus a margin. Save the layers to a GeoPackage. Use one feature from [the neighborhood layer](../data/README.md) or a boundary you can document and defend. Avoid publishing a layer without clear permission.

1. Work in Maryland State Plane meters (EPSG:26985). Filter to one neighborhood before making the mask. Keep enough context to see what the boundary cuts through.
2. Style separate copies of that feature as a line and an [inverted polygon fill](../guides/inverted_polygon_fill.md). Shade the outside. Keep the mask out of the key.
3. Build the layout. Make your own [legend patch](../guides/city_in_the_legend.md) from the projected neighborhood geometry. Simplify a copy only if needed. Use the actual outline for the boundary entry alone, not as the patch for every polygon.
4. Apply labels by feature class. On your type sheet list the open-licensed face, weight, size, color and placement for each level. Test the smallest label at the final page size. Include [OpenStreetMap attribution](https://www.openstreetmap.org/copyright).

**Bring:** A draft layout with the outline, mask and sample labels. Ask a reader to find one destination and describe the route across the edge before you explain it.

**Submit:** One map page, the type sheet from Activity 4 and [one memo](README.md#what-to-bring-and-submit). Save the styles and layout for later use.

## Three method checks

1. Geodata cover the route and margin; the intended neighborhood is isolated in the projected layer.
2. The mask highlights that feature and the outline entry uses its geometry without stretching it.
3. The type sheet specifies a hierarchy you actually applied to streets, landmarks and the neighborhood.

**Memo prompt:** Who drew the line? Name one destination the mask pushes back. What evidence would you need before claiming residents draw the same boundary? Describe one adjustment you made for your reader.

**For later:** Keep a label rule or framing choice. A final map can work better without a mask.
