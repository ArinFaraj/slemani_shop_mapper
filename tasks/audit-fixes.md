# Task: repairs from the audit of 28 December 2026

Gemini audited both branches (`main` 792df05, `tools` 69cbc59) as an outsider. Claude checked the points against the code on 28 December. This page says what to repair, in which order, and what to leave. For Gemini or any AI.

**Hand in** one patch per batch: `git diff > batch1.patch`, made against the newest `main` (batch 2 also touches `tools`: a second patch for that), plus the output of the tests. A person or another AI reads every line before it goes live, because these pages hold people's OpenStreetMap logins. So keep patches small, change nothing that isn't listed, and don't reformat.

## Batch 1: before other mappers use the site (`main`)
**Done: written by Gemini, checked by Claude, live since 28 December (pull request 4).**

1. **`claim.html` says nobody can start** (audit 3). Split `OPEN` into preparing (stays closed) and mapping (open). A section marked "To map" gets its "Map it" button. New note on closed ones: "Preparing opens when Galawezh, the second street, is done." On "To map" and "Done", link to `section.html?s=s<id>` if `sections/s<id>.geojson` exists. Red and amber sections also invite street photographers: `CONTRIBUTING.md#1-street-photographers`.
2. **`section.html` sends people to "the Road 39 page" to log in** (audit 9). Give it its own login: same client id, the login still returns to `index.html`, which finishes it and goes back. `ssm_back` in `index.html` may only accept `buildings.html` or `^section\.html\?s=s\d{3}$`, nothing else, or the login could be sent to a foreign page. The header link becomes "Sections" (`claim.html`).
3. **The changeset always names Mapbox** (audit 6). `imagery_used` in `section.html` names the satellite pictures that were really shown while the mapper worked, Mapbox, Bing or both. `source` always keeps Mapbox, because the outlines were read off it. (This page first asked for the same change in both; that was Claude's mistake.)
4. **Tests:** extend `tests/section_page.py` (tools) for 2 and 3. `tests/claim.py` can't run, it needs a file that isn't in the repo; write a small one that stands alone, with pretended GitHub answers for a free, a prepared and a finished section.

## Batch 2: before preparers start
**Done: written by Gemini, checked by Claude, live since 28 December (pull request 5).** The job "whole city" ran, and the claim map was counted again. To repeat: that job with saving on, `git pull`, `python3 sections.py`, compare with the old `sections.json`, put the new one on `main`.

1. **Which layout?** (audit 1 and 5) Decision: buildings and the street picture live in `sections/` and `section.html`. Shops stay on `roads.js`, `roads/<id>/` and the Shops page, with the section id as road id (`s198`). Both are in use, so nothing there is dead. Say this in `SKILL.md`, `playbook/4-pages.md` and `CONTRIBUTING.md`.
2. **`.github/check_road.py` refuses `sections/`** (audit 1). Allow exactly `sections/s\d{3}\.geojson` and `sections/s\d{3}/(left|right)(\.json|_\d{1,2}\.webp)`, only new files, with the checks the other files get: real WebP, valid JSON, no HTML in texts, places inside Slemani, size. `sections.json` stays forbidden. Don't loosen anything else.
3. **The roof lean belongs to the section** (audit 2). `draw_outlines.py` writes it into `outlines.geojson`, by satellite picture: `"lean": {"Mapbox": [east, north]}` in metres per floor. `section.html` reads it. If a picture has no value, draw the outlines on the ground and say so on the page; never borrow Road 39's numbers. Leave `mapbox.js`, `buildings.html` and `sheet.html` as they are, they belong to Road 39.
4. **Section numbers** (audit 4): one helper in `section_geo.py` that turns 198 and s198 into s198, used by every section script. Rename `roads/galawezh.md` to `roads/s198.md` and correct the links to it.
5. **The claim map can't be counted again** (not in the audit). The job "whole city" makes the photo list that `sections.py` needs and throws it away. Save it where `sections.py` finds it, without putting a huge file on `tools`. Until then new street photos don't change a street's colour.

## Batch 3: when there's time
`sheet.html` with `bg=Bing` or `f=1` (7); the two old photo-list jobs that only know Road 39, and saving `data` after a photo branch (8); scripts that fall back to Road 39 when an argument is missing should stop with a message instead (11); README's file list, `?v=3`, one folder layout for tests (13); one-off Road 39 scripts into `road39/` (14).

## Leave
- `buildings.html` for other roads (10): it stays the page of Road 39.
- Login settings from one place so that forks can log in (12): the login is only registered for this site, and that's intended. One place for them is fine, forks are no reason.
- Three-digit section numbers in `claim.html` (4), the cosine constant and `/tmp` paths (14): no effect here.
