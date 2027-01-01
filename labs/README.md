# Labs and grading rubric

[Syllabus](../SYLLABUS.md) · [Schedule](../SCHEDULE.md) · [Lab rubric](#lab-rubric) · [Final project](../final_project_spec.md)

Six labs at 7.5 course points each. The first four are common exercises. Do them in order, but don't try to make every method fit your final question. The last two build the basemap and working web page for that question.

The [mid-term project](../midterm/README.md) is separate: one Patapsco Valley panel, February 26 to March 12. It uses its own five-point rubric and the same [one-time revision policy](../SYLLABUS.md#submitting-and-revising-work) as the labs.

| Lab | Assigned | Critique | Due | Keep for later |
|:--|:--|:--|:--|:--|
| [1. Layout, hierarchy and type](lab01_layout_hierarchy_type.md) | Feb 1 | Feb 10 | Feb 15 | Type sheet, outline and a framing decision |
| [2. Choropleths in series](lab02_choropleths_in_series.md) | Feb 17 | Mar 3 | Mar 8 | Joined tracts and a test of what changes a reader's comparison |
| [3. Counting people and things](lab03_counting_people_and_things.md) | Mar 8 | Mar 24 | Mar 29 | A choice about count, area and apparent precision |
| [4. Multivariate maps and cartograms](lab04_multivariate_and_cartograms.md) | Mar 29 | Apr 7 | Apr 12 | A key someone else can read and a claim you can defend |
| [5. Terrain and project basemap](lab05_terrain_and_basemap.md) | Apr 12 | Apr 21 | Apr 26 | Your actual basemap and the start of your print draft |
| [6. Tiles for the web](lab06_tiles_for_the_web.md) | Apr 19 | Apr 28 (Part A) | May 3 | Your actual web draft |

## If a tool or service fails

Download the [local GIS kit](../downloads/ges383-fallbacks.zip) and [offline web starter](../downloads/ges383-offline-web.zip) before you need them. Unzip first. The numbered folders match the labs. Keep the original [studio kit](../downloads/ges383-studio.zip) too. Each **Fallback** section explains what changes and what to keep doing. Use the same rubric. Identify the substitute and one consequence in your existing caption or memo, not a separate report.

[1: QuickOSM](lab01_layout_hierarchy_type.md#fallback) · [2: Join](lab02_choropleths_in_series.md#fallback) · [3: Footprints](lab03_counting_people_and_things.md#fallback) · [4: Cartogram](lab04_multivariate_and_cartograms.md#fallback) · [5: Elevation](lab05_terrain_and_basemap.md#fallback) · [6: Tiles and web](lab06_tiles_for_the_web.md#fallback) · [Mid-term: Warp](../midterm/README.md#fallback)

## What to bring and submit

1. **At critique:** Bring the work in the brief's “Bring” line. It can be unfinished. Read a peer's work before hearing the explanation. Leave a specific observation and an edit to try. This is the [critique grade](../SYLLABUS.md#grading), not part of the lab score.
2. **At the start of the due date's class:** Submit the listed pages and one 250 to 500 word memo per lab on Blackboard. Combine pages, any specification sheet and memo into a single PDF. Lab 6 adds a site URL or private ZIP. A screen-ready export is enough.
3. **In the memo:** Use the lab prompt and at least two of the [four course questions](../README.md#four-questions-for-every-map). They can overlap. Name the data and workflow, point to a specific place on the map and explain a design decision you made or changed. Put numeric checks in a caption or the memo, not in a separate report.
4. **On the map:** Identify source, date, unit, author and necessary credits. Give the reader a key, scale or orientation where useful. Give each page a short caption or text description of its most important comparison. Avoid relying on hue alone. Open the actual export at reading size.
5. **After feedback:** Keep an editable QGIS project with relative paths, data and styles, and save versions rather than overwriting them. The [resubmission policy](../SYLLABUS.md#submitting-and-revising-work) applies to all six labs. Revising two selections for the portfolio is a separate task.

## Lab rubric

Each lab is graded out of **100**, converted to **7.5 course points**. For example, 84/100 earns 6.3 course points. The same ten checks apply to every lab. The three numbered method checks in each brief specify what counts as evidence for that lab.

| Area | Points | Checks, 10 points each |
|:--|--:|:--|
| Map design | 40 | **1.** Hierarchy directs attention to the intended comparison. **2.** Type and labels are readable at viewing size. **3.** Symbol, color and contrast support the data and work beyond hue alone. **4.** Layout, context or interaction lets a reader complete the intended task. |
| Data and method | 30 | **5–7.** One score for each of the brief's three method checks. Demonstrate them in the map, specification sheet, captions or memo. |
| Map memo | 20 | **8.** Use a specific mapped example to explain a workflow decision or revision. **9.** Answer the prompt and address two course questions through a concrete consequence for a reader or a person represented. |
| Craft and attribution | 10 | **10.** Exports or site open as intended, sources and permissions are clear, and credits, units, key and spelling survive export. |

### How each check is scored

| Score | What the evidence shows |
|:--|:--|
| 10 | Correct and complete. The map or explanation lets a reader verify the decision. |
| 8 | The intended reading works. A minor omission or inconsistency remains. |
| 6 | A substantial attempt, but an ambiguity or error changes a plausible reading. |
| 3 | A fragment is visible, but the reader cannot verify the decision. |
| 0 | No evidence for this check. |

For example, a correct percentage layer with one unclear denominator label is different from mapping a count as a rate. I score the first under craft and the second under method. One problem is not an automatic deduction in every row. Good work can use a simple style. You get no extra points for more layers, plugins or a public URL.

**If something breaks:** Save the message, test a smaller area and bring the file to studio. A documented alternate workflow demonstrating the same decision earns the same credit. Use the [data guide](../data/README.md) if a download fails. Don't upload restricted data to fix a sharing problem.
