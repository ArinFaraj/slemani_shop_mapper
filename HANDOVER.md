# Handover, 27 December 2026

For the next person or AI working on the tools. The method is in `.claude/skills/map-a-road/SKILL.md` and `playbook/`; the state of each road is in `roads/`. This page holds what isn't written there.

## Set up (Claude on claude.ai)
Attach the repo with push access, then clone both branches to exactly these folders, because the tests expect them:

```
/home/claude/slemani_shop_mapper    branch main, the live site
/home/claude/slemani_shop_tools     branch tools, with:  ln -s ../slemani_shop_mapper shop_mapper
```
`bash setup.sh` installs the Python packages. Check: `python3 road.py` prints road39, `python3 check_reading.py s198` ends with "the file is complete".

- The shell reaches GitHub but not Mapillary, OpenStreetMap or github.io. Those go through GitHub jobs (`fetch.sh`) or, for the live site, the cloud browser.
- After a push to `main` the site needs about 75 s. Every job commits to `tools`, so `git pull --rebase` before you commit.
- A new cloud browser has no Mapbox token. Rawaz enters it himself on `mapbox.html`; it never goes into a chat or the repo. Without it the pages show Bing.

## Works, used for real
Jobs "osm shops and streets", "shop signs", "front photos", "sign crops". `after_upload.sh`. Both pages for Road 39. `sections.py` and the claim map.

## Written, but never used on a real case
- **The scripts on a second road.** `ROAD=<id>` works in `road.py`, `build_strip.py`, `buildings.py`, `settle.py`, `check_upload.py`, `osm_notes.py`, `address39.py`, `drafts_geojson.py`. Road 39 builds to the same files as before; a real second road hasn't been tried. Expect small repairs, and make them in the scripts.
- **The check for pull requests** (`.github/check_road.py` on `main`): tried on examples only.
- **The claim forms:** nobody has confirmed yet that they open filled in on GitHub.
- `front_picture.py s198 solve` as a GitHub job: the first try on 27 Dec failed (torch and torchvision from different places) and showed green all the same. The second solved all four drives in 17 minutes and then stopped at the text detection, which this picture doesn't need; taken out. The third try is run 52070885983, which saves nothing: look in its log for "RESULT: cameras.json".

## Next piece of work: the buildings of section 198
1. Put `buildings_read.json` in `data/s198/`, run `python3 check_buildings.py s198`, then compare it with `data/s198/fronts/` building by building. Floors are the likeliest mistakes. Correct the file.
2. Add the road to `roads.js` on `main` with the id `s198`, so that it matches `data/s198/`. Its line is section 198 in `sections.json`; write it to `data/s198/road.geojson`.
3. `bash fetch.sh "osm shops and streets" "45.3939 35.5761 45.4006 35.5813" "s198"` for everything OpenStreetMap has around it.
4. Outlines: done for section 198, `data/s198/outlines.geojson` (`playbook/draw-buildings.md`). Steps 1, 3 and 4 are finished; 2 and 5 are next.
5. The page to check and upload them: **live**, `section.html?s=s198`, for every section. Written by Gemini, read, extended and tested by Claude on 27 Dec 2026. The picture of both street fronts is made (`data/s198/front/`, `playbook/front-picture.md`). Gemini makes its own on the branch `gemini-fronts`, without seeing ours; judge it by the table in the playbook and with `python3 check_front.py s198 <our front folder>`. The page shows the picture once the pull request `street-fronts` is merged; Rawaz said no to that until Gemini has had its turn. It moved two walls: left 15|16 to 336.9 m, right 20|21 to 307.8 m. Then it's the mapper's turn; after the upload, compare what's in OSM with `outlines.geojson`.

## Traps we fell into
- Mapillary gives two camera directions. `compass_angle` is the car's and wrong for side windows; use `computed_compass_angle`.
- Signs within 6 m share one cut-out number, but only the largest was read. The others are the thin white boxes in the front photos, and some of them are shops of their own.
- Corner buildings slid into side streets on Road 39, because roofs of shop buildings lean more than expected.
- A removal list made from data a few minutes old deleted a shop. Fetch OSM again right before.
- `tests/t60`, `t240`, `t270`, `t290` stop on the finished Road 39; `t300`, `t291`, `t250`, `two_roads`, `claim` run. `two_roads.py` needs its pretend site in `/tmp/site`, which has to be made again.

## To do, not urgent
- `sections.py` and `eligibility_map.py` need the list of all photos in the city. The job "whole city" makes it but throws it away, so the claim map can't be refreshed yet: run both scripts inside that job.
- "Send for review" (`playbook/4-pages.md`), a Kurdish version of the pages, a smaller upload limit for beginners.
- When section 198 is done: set `OPEN = true` in `claim.html`, remove "Not open yet" from `CONTRIBUTING.md`, and write there how much of a Claude plan a section takes.
