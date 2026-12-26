# Draw the buildings of a section (for Gemini or another AI)

Replace `s198` with your section everywhere. **You don't place corners and you don't draw. You read numbers off a satellite picture with a metre grid on it, and a script draws.** No token or key is needed: the picture is the Mapbox layer that OpenStreetMap's editor iD offers to mappers.

## Before you start
You need a browser that shows you pictures of a page. Open the first link in `data/s198/satellite.md` and close the welcome window. You should see roofs with a pink grid and labels like `R120/40`.
- **Can't open it, or see no picture?** Say so and stop. Name the links you still need. The person gives you a screenshot of each, and you go on from those.
- **Your browser may stop after a few pages** (Gemini's did after 4 on 27 Dec 2026). So save `outline.json` after every view, and hand in what you have.
- **For the person taking screenshots:** a phone screen is too small, it shows about a third of a view. Use a computer or a tablet held sideways, hide the sidebar, and check that the labels at both ends can be read. Give them to the AI directly; never put them in the repo, because the picture belongs to Mapbox.
- Never draw, save or log in in that editor.

## The grid
`R120/40` means: right side, 120 m along the section (**s**), 40 m away from the road's line (**c**). Lines are 10 m apart. Read to about 1 m by estimating between two lines. On a sloping edge read s and c at both ends.

## In and out
- **In:** `data/s198/buildings_read.json` (which buildings, in which order, with floors), the photos in `data/s198/fronts/`, the links in `data/s198/satellite.md`.
- **Out:** `data/s198/outline.json`. For section 198 it's already begun: front and back lines are in, one block is finished as an example (right 5 to 12), and `null` or an empty `points` is what you fill in. Change nothing else, except where you can see that a front or back line is wrong; then say so in `note`.

| Field | What it is |
|---|---|
| `blocks` | A row of attached buildings. `buildings` are their `order` numbers |
| `front`, `back` | The row's edge at the road and its edge behind, as `[s, c]` points on the roofs |
| `walls` | One more than there are buildings: start, every shared wall, end. A number is s. For a slanting wall give `[s at the front, s at the back]` |
| `backs` | Only for a building whose back isn't on the row's line: its number and its c |
| `own` | A building that stands alone or at an angle: its corners as `[s, c]`, in order around it |
| `guess` | Per side, the numbers of buildings with a wall or depth you guessed. The mapper looks at those first |
| `street`, `words`, `between` | The street's name in OSM, how its sides are called, and for each group of buildings which side streets it stands between, as OSM names them. The script writes the location note from it |
| `remarks`, `open` | What the mapper should know, in plain words: per building (`L6`), and for the whole section |
| `later` | Buildings the mapper decides about, with the reason |
| `lean` | Metres east and north, per floor, from a roof to its walls. The script uses it; you read roofs only |

## Read a block
1. **Match first, measure second.** Trust the list for the order, **not for its metres**: at the far end of section 198 they are up to 18 m off. Find something you can't mistake (a side street, a big white roof, a lone house) in both the photo and the satellite picture, and count buildings from there.
2. A shared wall shows as a straight line from front to back: a parapet, a dark gap, a change of roof colour or height. A tall building throws a long shadow over the road, a low one hardly any; that tells them apart.
3. At a wall between a tall and a low building, read the edge of the **tall** roof. If you can see a strip of its side wall, that strip isn't roof.
4. Can't see a wall? Compare the widths in the photos, divide the space, and say in `note` which walls are guesses. Don't make up certainty.
5. **Test every wall by asking what it cuts through.** A wall never runs through a white roof, a water tank or a row of solar panels. In the first trial (27 Dec 2026) four walls were the list's metres instead of readings, and one of them ran through the middle of a white roof.
6. A satellite picture can be older than the photos. If something has been built or pulled down since, the photos win; say so in `note`.

## Check
`python3 draw_outlines.py s198`
- `TO DO`: not read yet. `WRONG`: must be repaired (overlaps, inside a street). `LOOK`: may be right, look again. Where the satellite picture disagrees with the list's metres, `LOOK` is expected.
- Go on until the last line says "the outlines are complete". Don't move a wall just to silence a message; if you can't solve it, leave it and say so.

**Hand in:** `outline.json`, with the script's output and the walls you guessed. That check can't see whether a wall is in the right place, so a person or another AI then lays `outlines_roofs.geojson` over the satellite picture (second link in `satellite.md`) and compares.

## Put it on the site
Copy `data/s198/outlines.geojson` to `sections/s198.geojson` on `main` (or put it in your pull request). The page is `section.html?s=s198`. No new code. After changes to `section.html`: `python3 tests/section_page.py`.

## For whoever prepares a section
1. `data/s198/road.geojson` from `sections.json`, then `bash fetch.sh "osm shops and streets" "<box>" "s198"`.
2. `python3 grid.py s198`, push. Links are in `satellite.md`. iD loads a grid only on a fresh page: when changing from grid to outlines, open the link in a new tab.
3. Begin `outline.json`: blocks between side streets, front and back lines, one finished block as the example. An AI that did well before can do this too.
4. Measure `lean`: find a tall building whose side wall shows as a strip, measure the strip, divide by the floors. It differs from place to place (Road 39: 1.6 m west; here 0.4 m west).
