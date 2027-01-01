# GES 383: Statistical and Thematic Cartography

**Spring 2027 · UMBC · Geography and Environmental Systems · 4 credits**

[Schedule and readings](SCHEDULE.md) · [Grading](#grading) · [Labs and rubric](labs/README.md) · [Mid-term project](midterm/README.md) · [Final project and rubric](final_project_spec.md) · [Support](#support-and-university-notices)

| Course information | Details |
|:--|:--|
| Class | [Monday lecture and Wednesday lab](https://umbc.edu/academics/courses/ges-383/), both 2:30 to 5:00 p.m. Eastern, in person in **Sondheim 007** |
| Instructor | Associate Professor Dillon Mahmoudi (he/him, mah-moo-dee) · [dillonm@umbc.edu](mailto:dillonm@umbc.edu) |
| Office | Sondheim 211-I. Email for an appointment. Regular hours will be posted on Blackboard. |
| Recommended preparation | [GES 286](https://umbc.edu/academics/courses/ges-286/) or equivalent introductory GIS experience. Talk to me if you're unsure. If you've only used ArcGIS Pro, you're in the right place. No coding experience expected. |
| Course materials | Use the [schedule](SCHEDULE.md) for dates and readings, and [Blackboard](https://my3.my.umbc.edu/go/blackboard) for announcements, assigned chapters, submissions, feedback and grades. |

## What does a boundary do?

Look at the [two Baltimore maps](course_outline.md). In one, you can follow a band of tracts across the city line. In the other, the county recedes into gray. Which would you bring to a City Council hearing? Which would you bring to a meeting of tenants organizing on both sides of the line? What would you have to know before taking either map to that meeting?

We'll learn cartography by making choices like this in QGIS and putting the results in front of other people. A map of households who rent might help an organizer decide where to knock on doors. It tells us little about who owns the buildings, sets the rents or does the work of keeping those homes livable. Sometimes the most important design decision is to change the subject of the map.

We'll read critical, feminist and Black geographers alongside cartographers. With [W. E. B. Du Bois and the Atlanta University team](guides/reading_maps.md), we'll ask how a pair of maps could challenge a racist account of Black life. We'll try their use of space, lettering and color, then test where the comparison breaks down. When we make tiles, we'll trace whose labor puts a street on a supposedly free basemap and which places disappear at the next zoom. Your job is to show how an answer changes the map you make.

## What you will learn

By the gallery you should be able to:

- Build a QGIS project and print layout with a legible hierarchy of type, symbols, color, context and sources. Use real geometry in a legend and an inverted polygon fill when it serves a purpose.
- Choose a projection, extent, unit, denominator and classification. Show what changes under another choice, including where the data are missing or uncertain.
- Style a categorical raster, change its cell size and explain what a visitor can no longer see at the same map scale.
- Make and compare choropleth, proportional symbol, dot density, dasymetric, bivariate and cartogram maps. Explain why you would reject a technique as well as why you would use it.
- Design a basemap, generalize it across scales, generate raster and vector tiles, and adapt a MapLibre page for an interaction a reader can use.
- Identify who produced the data and categories, whose interests they serve and who could be harmed by distribution. Revise a map in response to a reader and explain the change.

## How we work

Mondays usually start with a reading, a map and a demonstration. Wednesdays are studio: a short exercise, time to make something, then a critique. Read before the meeting listed. Bring your working folder, a backup and a specific question. A broken join is useful material for studio. Show us what you expected and what happened.

For critique, let a reader look first without an explanation. Ask what they see and where. A useful comment names a feature, the reading it invites and a change worth testing. You can disagree with the advice. Be ready to say why.

### Mid-term project: a park visitor panel

From **February 26 to March 12**, make a one-page [interpretive panel for Patapsco Valley State Park](midterm/README.md). Compare the same land cover at 10 and 50 meters. Ask what the colors tell a visitor about the river and what they leave out about the people who crossed it for work. Submit the PDF on Blackboard by **Friday, March 12 at 2:30 p.m. Eastern**. This is separate from the six labs and your final project. No lab memo or seventh critique.

### One question in two media

The [individual final project](final_project_spec.md) is one thematic map designed for print and again for the web. Labs 1 to 4 give everyone comparable problems to work through in Baltimore and Maryland. You can try out different interests without committing to a place in January.

| When | What to do |
|:--|:--|
| Feb 24 | Open a possible source in studio. Change your mind if the geography or fields don't fit. |
| Mar 10 | Submit a one-page proposal with a question, reader and evidence you have inspected. |
| Apr 5 | Test a rough map with a classmate. Keep one observation. No submission or grade. |
| Apr 12 to May 3 | Build your project's basemap in Lab 5 and its working web map in Lab 6. Use the same files. |
| May 3 and 5 | Bring the print draft and Lab 6 page for peer review on May 3. Use May 5 to revise both. |
| Final exam slot | Show the revised pair in our gallery and submit your portfolio at the start. See the [gallery schedule](SCHEDULE.md#finals-map-gallery). |

## Software and readings

You do not need to buy a book, typeface, software license or web hosting. Use a lab computer or your own. Keep a copy of your work somewhere other than the lab machine.

- **Week 1:** [QGIS 4.4](https://qgis.org/download/) (4.4.0 in Sondheim 007 and 001), a plain text editor and a GitHub account for the repository exercises. Download and unzip the course files; keep the [demo project and GeoPackage](data/README.md) together. Start your own portfolio folder. Do not turn on public hosting just to submit a lab.
- **In studio:** We'll add QuickOSM, qgis2web, GeoParquet Downloader, Bivariate Renderer, cartogram3 and QGIS2VectorTiles as we need them. Use open-licensed fonts. Check color in the QGIS preview. We'll practice GeoPackage, GeoJSON, XYZ and PMTiles, and try GeoParquet, FlatGeobuf and cloud-hosted elevation where they're useful. You can adapt the [provided web page](web_template/README.md).
- **Reading list:** Use the [weekly guide](READINGS.md) for selections, links and alternatives. The [schedule](SCHEDULE.md) says when to read. For books and subscription articles, check Blackboard or the library. If access fails, use the listed alternative and let me know. Do not buy a text or pay for an article.
- **Offline work:** Keep the [local GIS kit and web starter](labs/README.md#if-a-tool-or-service-fails) with your course files. Each lab and the mid-term have a Fallback section. An equivalent workflow earns the same credit.
- **Keep handy:** [Axis Maps Cartography Guide](https://www.axismaps.com/guide), [Data Feminism](https://data-feminism.mitpress.mit.edu/) and the [QGIS user manual](https://docs.qgis.org/4.4/en/docs/user_manual/). Graser and Peterson's QGIS Map Design (2nd ed., Locate Press) is a useful extra reference.

## Grading

Each percentage point is one point out of 100 for the semester. You must complete **all six labs and the final project** to pass.

| Work | Course weight | What I look for |
|:--|--:|:--|
| Mapping activities | 10% | Ten short in-class exercises at 1 each: a genuine attempt you can show (0.5) and one observation about the result (0.5). |
| Map objects and lab critiques | 10% | Four cited map posts at 1 each, plus useful feedback at six lab critiques at 1 each. |
| [Six labs](labs/README.md#lab-rubric) | 45% | 7.5 each. Design, data and method, interpretation, and craft. |
| [Mid-term project](midterm/README.md#mid-term-rubric) | 5% | One visitor panel: raster method, fair comparison, visitor design, interpretation and care. |
| [Project proposal](final_project_spec.md#proposal) | 5% | A feasible comparison for a specific reader. |
| [Project draft and peer review](final_project_spec.md#draft-and-peer-review) | 5% | A readable pair, a written critique and a revision decision. |
| [Final maps and portfolio](final_project_spec.md#final-maps-and-portfolio) | 20% | The revised print and web pair, a short memo and two revised lab pieces. |
| **Total** | **100%** | No extra credit. |

**Letter grades:** A at 90 or above, B at 80 to below 90, C at 70 to below 80, D at 60 to below 70, F below 60.

**Activities:** Show your work in class or post the result and your observation on Blackboard by the end of the meeting. A screenshot, sketch, short note or accessible equivalent is enough. These are experiments. A failed attempt with a good observation can earn full credit.

**Map objects:** Before Monday's class on the [four dates listed](SCHEDULE.md#due-dates), post a map, graphic or article to the Blackboard discussion. Identify the maker and cite or link the original (0.5). Write a few sentences pointing to a design decision and how it affects your reading (0.5).

**Lab critiques:** Bring the draft described in each brief. Give a peer one specific reading of their map (0.5) and one change to test, with a reason (0.5). Leave them a short written or accessible note. Lab 6's critique is April 28. The May 3 project review counts only in the project grade. If you need another way to participate, contact me to arrange an exchange.

## Submitting and revising work

- **When and where:** Submit on Blackboard by the start of class on the listed date unless an activity or brief specifies otherwise. Bring drafts ready to open. The final portfolio is due at the start of our gallery. Use Eastern time. I'll announce changes on Blackboard and update the schedule; follow the most recent announcement if they differ.
- **Extensions and late work:** Ask before the deadline if you need more time. If something unexpected prevents that, contact me as soon as you can. Without advance permission, late assignments lose one letter grade per day. Approved accommodations apply.
- **Lab and mid-term revision:** You may resubmit each on-time lab and the on-time mid-term project once, within one week of its return. The grade for that assignment is the average of the original and revised scores. For the mid-term, the week starts on March 22 or the date feedback is returned, whichever is later. Nothing is due over spring break. Improving an older piece for the portfolio does not reopen its lab grade.
- **Sharing is your decision:** Use GitHub Pages for public work or submit the same working site privately as a ZIP on Blackboard, with instructions to open it. Both earn the same credit. A pseudonym is fine. Tell me if access to a platform is a barrier. Never put sensitive data, restricted files or keys in a public repository, even temporarily.

## Authorship and care

Help each other troubleshoot. Make your own maps, layouts and written interpretations. Credit the people who helped, including borrowed code, styles, fonts and design ideas. Credit data on the map, not just in a memo. If you use an AI tool to troubleshoot, identify the tool, what it suggested and how you checked it. Do not give it private records or ask it to do your interpretation or peer review.

Cheating, fabrication, plagiarism and helping someone misrepresent work violate [UMBC's academic integrity standards](https://academicconduct.umbc.edu/resources-for-students/). Misconduct may result in a failing grade and disciplinary action. Follow the [course license](LICENSE); readings and third-party data have separate terms. Your own work is yours.

You never need to disclose a personal experience to do an assignment. Do not identify households or expose a sensitive site. Aggregate, omit or change the question if necessary. A private submission does not undo harm to people in the data.

## Support and university notices

Contact me from your UMBC address. I normally respond within 24 hours on weekdays and 48 on weekends. An evening email from me does not require an immediate reply. Check UMBC email and Blackboard daily. If the university closes or delays opening, follow campus instructions and check Blackboard before traveling. Tell me if your commute is unsafe.

Please read [UMBC's official 2026–27 syllabus statements](https://ecr.umbc.edu/sample-title-ix-responsible-employee-syllabus-language/), incorporated here. They cover disability access, sex discrimination and violence, mandated reporting, pregnant and parenting students, religious observance, and discrimination, hate and bias.

- **Access:** Contact [Disability Access and Resources](https://accessibility.umbc.edu/) at [disability@umbc.edu](mailto:disability@umbc.edu) or 410-455-2459. Talk with me about approved accommodations, accessible data tables, high-contrast or tactile maps, screen-reader-friendly materials or a different critique format.
- **Reporting and confidential support:** Faculty and teaching assistants are mandated reporters, including for past disclosures of sexual misconduct. I must share known information with the Title IX Coordinator. Faculty must also report suspected child abuse or neglect. Before sharing, you may prefer [confidential support](https://ecr.umbc.edu/resources-3/), including Retriever Integrated Health at 410-455-2472.
- **Equity and access to class:** Contact the [Office of Equity and Civil Rights](https://ecr.umbc.edu/sample-title-ix-responsible-employee-syllabus-language/) at [ecr@umbc.edu](mailto:ecr@umbc.edu) or 410-455-1717 for reporting, support and pregnancy or parenting accommodations. Let me know early about religious observances so we can arrange missed work without penalty.
- **Academic support:** The [Academic Success Center](https://academicsuccess.umbc.edu/) offers tutoring, writing help and academic advocacy. Check the [undergraduate calendar](https://registrar.umbc.edu/spring-undergraduate-academic-calendar/) for enrollment deadlines, including February 5 for schedule adjustment and April 2 for withdrawal from an individual course.
