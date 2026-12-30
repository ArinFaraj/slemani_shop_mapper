---
name: map-a-road
description: Map the shops of a street in Slemani into OpenStreetMap from Mapillary photos with the Slemani Shop Mapper, or check an upload. Use for any road, building, shop sign or changeset in that project.
---
# Map a road (Slemani Shop Mapper)

**The mapper** in these pages is the person you work for: Rawaz, or whoever claimed the section. `CONTRIBUTING.md` on `main` has three roles: a preparer works with you and sends suggestions, a mapper decides and uploads, a street checker photographs the mapped shops with Fotoshi. If your person is a preparer, stop before the upload and mark what is unsure. Work in their copy of the repo.

Repo `rawazrauf/slemani_shop_mapper`: `main` is the live site, `tools` is everything that builds it. Clone both, then in the tools copy: `ln -s ../slemani_shop_mapper shop_mapper`. Read this page and only the playbook page for the step you are on. Then read the road's own page, `roads/<id>.md`: it says what is done and what is next. Working on the scripts themselves? `HANDOVER.md` too.

Buildings and the street picture live in `sections/` and `section.html`. Shops stay on `roads.js`, `roads/<id>/` and the Shops page, with the section id as road id (`s198`). Run the shop tools with `ROAD=<id>` in front (`ROAD=s198 python3 build_strip.py s198_north <strip>`); without it they work on Road 39.

| Step | Page | Who |
|---|---|---|
| 1 Choose the road, fetch photos and Mapillary's shop signs | `playbook/1-prepare.md` | GitHub jobs, then Claude |
| 2 Buildings: described from photos first, then measured on the satellite picture and drawn by a script | `playbook/describe-buildings.md`, `playbook/draw-buildings.md`, `playbook/2-buildings.md` | Gemini or another AI describes and measures, Claude checks, the mapper checks and uploads |
| 2b The picture of the whole street front, both sides | `playbook/front-picture.md` | Gemini or another AI makes it and lines it up, Claude checks |
| 3 Shops: cut the signs out of Mapillary first, read them, only then look for gaps | `playbook/3-signs.md`, `playbook/read-signs.md` | Gemini or another AI reads, Claude checks |
| 4 Page, tests, publish | `playbook/4-pages.md` | Claude |
| 5 After an upload | `playbook/5-after-upload.md` | one command |

## Spend little (the reason this page exists)
Every step makes Claude read the whole chat again. In the last stretch of Road 39 (26 Dec 2026) that re-reading was about 70% of the usage: roughly 520,000 tokens for each of 93 steps. So:
1. One chat per road, and a new chat for each step of a long road. End a step by writing what the next chat needs into the road's own page, `roads/<id>.md` on `tools`.
2. Default to Sonnet at medium effort. Use Opus only for a new kind of problem, or when Sonnet has failed at the same thing twice.
3. Do several things in one command. Print at most about 40 lines. Never print a whole data file.
4. Look at signs 12 to 16 at a time with `crop_sheet.py`, not one picture after another.
5. Long or repeated work runs as a GitHub job ("Fetch data"), not in the chat.
6. Ask the mapper to upload everything first and write once. Then run one check.
7. Use the live page in the cloud browser once per publish, only when something visual changed.

## Rules that don't change
- The mapper uploads to OSM, under their own login. Never upload, never log in to OSM, never press an upload or correction button.
- **A mapper can always change the Mapillary photo, of buildings and of shops, also when they are in OSM already (Rawaz, 30 Dec 2026).** Finding a better shot by hand takes long, so no page may lock the photo or leave it out.
- Buildings first, then shops. Both sides of the road complete before they are asked to check anything.
- Tags follow the OSM wiki. Every shop has: name (as on the sign), `name:ckb`/`name:ar`/`name:en` where the sign has them, a type, `level` (street level 0), `mapillary`, `check_date` (day of the newest photo showing the shop), `addr:street`, `addr:street:en`, `addr:city=سلێمانی`, `addr:postcode=46001`. شەقام is Street.
- Never invent a name, spelling or phone number. Compare letter by letter with the sign. If it can't be read, leave it empty and say so.
- Newest photo wins. A shop is gone only if the newest clear photo shows something else there.
- Never change what the mapper drew without evidence they can see. Show a picture before asking for a decision.
- Read OSM again right before preparing corrections or removals (Maad Center was lost on 26 Dec 2026 because this was skipped).
- Don't review road names, road numbers or speed limits.
- Secrets: `MLY_TOKEN` is a GitHub secret. The Mapbox token stays in browsers. No key ever goes into the repo or a chat. Each project has its own OSM app.
- Never empty `main`. Never run `buildings.py` for a road whose buildings are already in OSM.
- Rawaz works on an iPhone and an iPad: short answers, one next step, links that open on a phone.
