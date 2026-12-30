# Lab 2: Choropleths in series

**Assigned** Wed Feb 17. **Draft** Wed Mar 3. **Due** Mon Mar 8.

Show how classification and framing change the story the same numbers tell.

## Data

- American Community Survey five-year estimates for Maryland tracts, with margins of error
- `tracts`, `city_legal`, and `city_shoreline` from [`data/baltimore.gpkg`](../data/) for Part B

## Part A: One variable, three classifications

1. Choose one variable for Maryland. Turn it into a rate or percentage, and say what the denominator is.
2. Choose a projection for the state and explain why.
3. Map the variable three ways, using three classification methods. Keep the color ramp and number of classes the same.
4. Arrange the three maps on one page with matching legends.

## Part B: The city, with and without the county

1. Make a choropleth of Baltimore City and Baltimore County. Put [the city's outline in the legend](../guides/city_in_the_legend.md), following Figure 1 in [The Ground Rent Machine](https://www.tandfonline.com/doi/full/10.1080/24694452.2024.2353172).
2. Duplicate the layout. In the copy, shade everything outside the city with an [inverted polygon fill](../guides/inverted_polygon_fill.md).
3. Place the two maps side by side.

## Turn in

- Part A and Part B as one-page PDFs
- A map memo

## Question for the memo

What does each map in Part B argue? Which would you publish, for whom, and what would readers of the other map have learned?
