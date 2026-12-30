# Lab 1: Layout, hierarchy, and type

**Assigned** Mon Feb 1. **Draft** Wed Feb 10. **Due** Mon Feb 15.

Make a one-page reference map of a Baltimore neighborhood from OpenStreetMap data. The neighborhood should stand out from its surroundings, and its outline should appear in the legend in its own shape.

## Data

- OpenStreetMap streets, buildings, parks, and water, downloaded with QuickOSM
- `neighborhoods` from [`data/baltimore.gpkg`](../data/), or a boundary you draw and can defend

## Steps

1. Download OpenStreetMap data for the neighborhood and a margin around it. Save every layer to one GeoPackage.
2. Set the project to EPSG:26985.
3. Sort your layers into three levels: what readers see first, second, and last. Style them in that order.
4. Highlight the neighborhood with an [inverted polygon fill](../guides/inverted_polygon_fill.md).
5. Label streets, landmarks, and the neighborhood using your type specification sheet from Week 3.
6. Build the layout with a title, legend, scale, and sources. Put [the neighborhood's shape in the legend](../guides/city_in_the_legend.md).

## Turn in

- The map as a one-page PDF
- Your type specification sheet
- A map memo

## Question for the memo

Whose boundary did you use? Name one place that the inverted fill pushes into the background, and say whether residents would agree that it is outside the neighborhood.
