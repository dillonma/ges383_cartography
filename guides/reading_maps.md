# Reading a map before making one

[Reading list](../READINGS.md) · [Two Georgias](#two-georgias) · [The spiral](#the-spiral) · [Basemap test](#two-bases-one-question)

Cover the title. Where did you look first? Uncover it. Did the title name the comparison you just made? Try this with the two plates here and then with a partner’s map. These are studio experiments, not additional submissions.

## The audience in Paris

W. E. B. Du Bois and students at Atlanta University prepared statistical graphics for the 1900 Paris Exposition. The exhibit put Black researchers in a position to produce knowledge about Black life for an international audience. Read [Du Bois’s own account](http://www.webdubois.org/dbANParis.html) beside the [Library of Congress account of the photographs](https://www.loc.gov/collections/african-american-photographs-1900-paris-exposition/articles-and-essays/materials-compiled-by-web-du-bois/). What could a photograph contest that a table could not? What could a map establish that one portrait could not?

In [Alderman, Inwood and Bottone’s Figure 1](https://www.sciencedirect.com/science/article/pii/S0016718521000300), the Georgia study opens at the scale of the Atlantic. What history becomes possible to tell at that scale? When we frame Baltimore at the city line, what history of housing or work might we cut out?

The originals retain historical racial terminology. Use quotation marks when naming a historical category. On a contemporary map, identify the actual survey category, who defined it and whom it counts. Do not treat a government category as a community speaking for itself.

## Two Georgias

![Georgia county maps for 1870 at upper left and 1880 at lower right. Seven colored circles form a shared key split across the two open corners. The classes are population counts.](../assets/georgia-counties.jpg)

**Plate credit:** W. E. B. Du Bois, Georgia county population, circa 1900. [Library of Congress, item 2013650425](https://www.loc.gov/item/2013650425/). No known restrictions on publication. Open the catalog record for the full-size image and original title.

1. **Follow the diagonal.** Move from the uppercase heading to 1870, then to 1880. The shape of Georgia makes space for the key in two corners. What does this save? How often does your eye have to cross the sheet to read the classes in order?
2. **Read the numbers.** Find the red and green circles and read both ranges aloud. The red class is 5,000 to 10,000 and the dark green class is under 1,000. Could you tell which was larger with the labels covered? A memorable hue and an ordered sequence of lightness do different jobs.
3. **Change the question.** A county count does not tell you the share of residents who were Black. What else would you need? Why might the size of a Black population itself matter to someone arguing for institutions or political representation?

**In QGIS:** In [Lab 1](../labs/lab01_layout_hierarchy_type.md), move the key without covering the route. In [Lab 2](../labs/lab02_choropleths_in_series.md), duplicate a layout and offset the frames. Keep their scale and size identical. Label the frames by what actually changes. Use one data key only when the breaks match. A reader who cannot find the same tract twice has given you a reason to revise.

## The spiral

![Three short colored line segments turn sharply above a red line that coils several times. The long red segment represents people in the country and villages. A number sits inside its coil.](../assets/city-rural.jpg)

**Plate credit:** W. E. B. Du Bois, “City and rural population. 1890,” circa 1900. [Library of Congress, item 2013650430](https://www.loc.gov/item/2013650430/). No known restrictions on publication.

The red line keeps turning after the shorter urban segments end. Follow it with a finger. Which category commands attention? Which two quantities are hardest to compare? Separate the force of the contrast from the precision of your estimate. This is a statistical graphic, not a map of a journey.

**In QGIS:** In [Lab 3](../labs/lab03_counting_people_and_things.md), put a count beside one circle. Let a single accent draw attention to the comparison. Then hide the number and ask a partner to estimate the ratio from the circles alone. Keep the key and area scaling. Decide whether the direct label earns its space.

**If you borrow a device:** In the existing credit line name the plate, the maker and the change. For example: “Paired layout adapted from W. E. B. Du Bois’s Georgia county maps, circa 1900, Library of Congress 2013650425. Here the boundary treatment changes, not the year.” Borrowing a palette alone does not carry the political argument with it.

## Two bases, one question

A rider changing buses and a driver looking for an interchange may stand at the same corner. Which one does a default road hierarchy help? Try this with the [Week 11 readings](../READINGS.md#week-11). You can use your own local layers without a commercial account.

1. **Fix the evidence.** Choose one place, reader and task. Set a spatial bookmark and note the scale. Duplicate your context layers, not the subject. Save a theme for each arrangement in QGIS. Keep extent, projection, subject, opacity and breaks identical.
2. **Change one rule.** Give major roads first claim on label space. In the other theme, change only label priority to favor local streets or documented places of care. If you compare two providers instead, record that the source data may also differ. Do not attribute a difference to styling without checking.
3. **Let someone try.** Ask a partner to locate a particular destination in both views. Start without an explanation. Which mark did they follow? Would that mark help someone walking there, or just someone driving past?
4. **Investigate an absence.** Does the feature exist in the table? Is it filtered out, outside its scale range, or losing a label collision? If the source is opaque, say “not displayed here.” Never infer that the place does not exist.
5. **Follow the work.** Who supplied that name, who could correct it, and who pays to serve it? Change zoom once. Inspect the tiles in [Lab 6](../labs/lab06_tiles_for_the_web.md). A label painted into a PNG cannot be edited like a field in the source.

Use the observation in [Lab 5](../labs/lab05_terrain_and_basemap.md), not a third submitted layout. A useful statement has a location, a reader, evidence and a change: “At this corner the arterial label displaced the street name my reader needed. Both names were in the table. I changed the priority, not the data.” An equally good outcome is evidence for keeping the first design.
