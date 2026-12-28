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
Jobs "osm shops and streets", "shop signs", "front photos" (also with `198 drive <day>` and `198 solve`, 25 minutes), "sign crops". `after_upload.sh`. Both pages for Road 39. `sections.py` and the claim map.

## Written, but never used on a real case
- **The scripts on a second road.** `ROAD=<id>` works in `road.py`, `build_strip.py`, `buildings.py`, `settle.py`, `check_upload.py`, `osm_notes.py`, `address39.py`, `drafts_geojson.py`. Road 39 builds to the same files as before; a real second road hasn't been tried. Expect small repairs, and make them in the scripts.
- **The check for pull requests** (`.github/check_road.py` on `main`): tried on examples only.
- **The claim forms:** nobody has confirmed yet that they open filled in on GitHub.

## Next piece of work: the buildings of section 198
1. Put `buildings_read.json` in `data/s198/`, run `python3 check_buildings.py s198`, then compare it with `data/s198/fronts/` building by building. Floors are the likeliest mistakes. Correct the file.
2. Add the road to `roads.js` on `main` with the id `s198`, so that it matches `data/s198/`. Its line is section 198 in `sections.json`; write it to `data/s198/road.geojson`.
3. `bash fetch.sh "osm shops and streets" "45.3939 35.5761 45.4006 35.5813" "s198"` for everything OpenStreetMap has around it.
4. Outlines: done for section 198, `data/s198/outlines.geojson` (`playbook/draw-buildings.md`). Steps 1, 3 and 4 are finished; 2 and 5 are next.
5. The page to check and upload them: **live**, `section.html?s=s198`, for every section. Written by Gemini, read, extended and tested by Claude on 27 Dec 2026. The picture of both street fronts is made (`data/s198/front/`, `playbook/front-picture.md`). Gemini made its own on the branch `gemini-fronts` without seeing ours. Judged on 27 Dec: about as good as Claude's; the version in use is Gemini's with corrections (`pins.json`, `front_report.md`). It's on the live page since 27 Dec, 11:35. The boxes also line up in desktop browsers since 14:40. It moved one wall, right 20|21 to 307.8 m. (Left 15|16 was moved too, by mistake, and put back.) Then it's the mapper's turn; after the upload, compare what's in OSM with `outlines.geojson`.

## Sections prepared by others (28 Dec 2026)
- **One sentence** for the preparer: "Prepare section 291: do the next step." `next_step.py` looks at the files, runs the checks and names one step and one page. Five steps, a new chat for each.
- **The label `approved` on a claim** starts the job "Prepare a section" (`.github/workflows/prepare_section.yml` on `main`): signs, front photos, OSM and grid in about 5 minutes, then a comment with the sentence; then the drive photos (branch `photos-s291`) and the camera positions. By hand: Actions, Prepare a section, the number. `data/<id>/job.json` says whether the camera positions worked.
- **Handed in:** a pull request into `tools` with files of one section only (`check_road.py` refuses anything else), or a zip on the claim: `python3 next_step.py 291 section_s291.zip`. Read `stuck.md`, `front_report.md` and `shops_report.md` first. After merging: `python3 publish_section.py s291`, commit `sections/` on `main`, label `prepared`. When the section is finished, delete the branch `photos-<id>`; it's big.
- The outlines and points overlap nothing only as long as OSM hasn't changed. Fetch OSM again before a mapper uploads.
- **Tried on section 291** (212 m) with made-up readings, not with an AI doing the reading. Its right side has no photos from 140 to 200 m on 15 October; since then the job adds a second day.

## Traps we fell into
- Mapillary gives two camera directions. `compass_angle` is the car's and wrong for side windows; use `computed_compass_angle`.
- Signs within 6 m share one cut-out number, but only the largest was read. The others are the thin white boxes in the front photos, and some of them are shops of their own.
- Corner buildings slid into side streets on Road 39, because roofs of shop buildings lean more than expected.
- A removal list made from data a few minutes old deleted a shop. Fetch OSM again right before.
- `tests/t60`, `t240`, `t270`, `t290` stop on the finished Road 39; `t300`, `t291`, `t250`, `two_roads`, `claim` run. `two_roads.py` needs its pretend site in `/tmp/site`, which has to be made again.

## To do, not urgent
- **Counting the claim map again** (done on 28 Dec 2026, about 10 minutes): `bash fetch.sh "whole city"`, `git pull`, `python3 sections.py` (it takes the photo list from the branch `city-images`), compare with the old `sections.json`: numbers and lines must be the same. Then put it on `main`.
- "Send for review" (`playbook/4-pages.md`), a Kurdish version of the pages, a smaller upload limit for beginners.
- When section 198 is done: set `OPEN = true` in `claim.html`, change "Not yet" for preparers in `CONTRIBUTING.md` and the README, and write there how much of an AI plan a section takes.
