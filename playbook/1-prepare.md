# 1. Choose the road and fetch

**Sections reach whole blocks.** `start_section.py` lengthens the line of a section to the next side street at both ends (`blocks.py`, up to 120 m; `python3 blocks.py 205` shows it). The claim map keeps its numbers and lines. So two neighbouring sections can share a block: whoever comes second finds its buildings in OSM and doesn't draw them again.

## Gate: is the road filmed well enough? (Rawaz's idea, 26 Dec 2026)
`qualify_road.py` counts, for every 10 m, on how many different days Mapillary has a daylight photo of the left side, the right side and the view ahead. Do nothing else for a road until it has passed.

| Result | When | Then |
|---|---|---|
| READY | both sides and the front view on two or more days for 95% of the road, and 95% seen in the last 6 months | go |
| USABLE | at least one day for 95% of each | go, but show the mapper the thin spots first; they decide whether to film them |
| NOT ENOUGH | anything less | stop, and say which stretches and which side to film |

**Numbered sections and claims:** `claim.html` on `main` shows `sections.json` (794 sections on 26 Dec 2026: 28 ready, 59 usable, 707 to film). `python3 sections.py <city_images.json>` counts their coverage again and keeps the numbers; never delete `sections.json` once somebody has claimed. Claims are GitHub issues called "Section 123: ...", with the label `claim`:
- open: asked for. Rawaz says yes by adding `approved`.
- `prepared`: the pull request is in, waiting for a mapper.
- closed as completed: done. Closed as not planned: free again.
People can claim only when `OPEN` in `claim.html` is true; `?preview=1` shows the buttons before that.

**The whole city on one map:** `docs/eligibility-map.png` on `main`. To refresh it after new drives: the job "whole city", then `python3 eligibility_map.py` (15 seconds) and `python3 eligibility_draw.py`. It works in sections of up to 500 m.

26 Dec 2026: options 1 and 2 (Galawezh) READY. Option 5 USABLE (one side has a thin 80 m). Road 39 itself only USABLE (north side 91% on two days), and it was mapped well, so thin spots alone shouldn't block a road.
The count can't see a camera that slipped, glare, banners, roadworks or a bus in front of a shop. Look at one photo every 50 m of the best drive on each side before saying yes.

**What to ask for when it isn't enough:**
- Front: a dashcam, one pass in each direction, on two different days.
- Sides: a dashcam or phone at the side window, held sideways (landscape), pointing straight at the shops and high enough for upper floors. Passes in both directions, because the passenger window shows the near side. Two different days, because parked cars change.
- Daylight, slowly, in the lane nearest the shops. Wait for the GPS fix before setting off, and check that the camera sits tight (it slipped on 25 Jul 2026).
- A phone is fine. Its positions are weaker, but shops are placed from Mapillary's sign points and the street picture.
- After uploading, wait until Mapillary has processed the photos and shows its store signs there, then run the check again.

**360 cameras: accepted on trial, never tested here.** One pass sees both sides and the front, so two passes on different days are enough. Our street picture and sign cut-outs expect flat photos, so flat side and front views have to be cut out of the 360 photos first. Do one block, compare the signs that can be read with a normal drive, and only then the rest. Mark the road "360 trial" in the status document.

**To build:** the check as its own GitHub job for any road (today it needs the photo list of the whole city, branch `city-images`; that list doesn't mark 360 photos: add `is_pano`), and later the result on the site's road menu.

## Then

- Section of 500 m or less, between side streets, both sides filmed in 2026. Look at the newest windscreen photos for roadworks before ranking.
- Next, on Rawaz's go: Ring Road option 2 (Galawezh, 407 m, about 50 shops), then 5, then 1. Numbers: `next_road/options.json` and the project's `next-road-options` document.
- **Before drafting anything, get all of OSM around the road** (Rawaz, 26 Dec 2026): `bash fetch.sh "osm shops and streets" "<west south east north>" "<id>"`, with 150 m to spare on each side. It saves `data/around_<road name>.json` with every building, street, wall, park, power line, point and relation, straight from OSM. On Road 39 only buildings and shops were kept at first, so corner buildings ended up in side streets and one block ran into the outline of the Bakhtyari Mosque.
- Jobs: `bash fetch.sh "<task>" "<box: west south east north>" "<ids>"`, then `git pull`. Tasks: store signs, dashcam photos list, iphone photos list, osm shops and streets, building footprints, end of a drive, look up photos, photos, sign crops, street signs, playback photos.
- **Shop signs come out of Mapillary's API first** (page 3, part A), before any street picture. Galawezh already has 396 store-sign points within 45 m of the road (`data/city_store_signs.json`), for an estimated 50 shops.
- Pick the newest side-facing drive of each side, not the sharpest one. A drive on the far carriageway shows upper floors better.
- Street picture: `reconstruct.py` (COLMAP, 25 to 30 min on 2 cores), `facade_strip.py`, `join_strips.py`. Dashcam: use the top 56% of the photo, lens in `data/dash_lens.json`. iPhone wide lens fixed at 822 px.
- `captured_at` of dashcam photos is local time stored as UTC. iPhone times are real UTC. Dashcam positions are 5 to 10 m off along the road.
- Autumn 2025 photos: some fronts are hidden by election banners. Use 2026 photos there.
- **At the start, list the older OSM points on the road without `check_date`,** so the clean-up goes out together with the shops.

**A numbered section of the claim map needs none of this by hand:** the job "Prepare a section" does it when the claim is approved (`HANDOVER.md`, "Sections prepared by others"). What follows is the way Road 39 was done.

## Start a road
1. Add it to `roads.js` on `main`: id, name, folder `roads/<id>/`, the two sides and their words, its address tags, its box, its length. The road menu shows by itself.
2. Its files: data in `data/<id>/` (`road.geojson`, `images.geojson`, and what the fetch below writes), lists in `walk/<id>_north.py` and `<id>_south.py` ("south" is just the name of the second side), pages in `roads/<id>/`.
3. Write `roads/<id>.md` on `tools`: what is done, what is next, what was decided.

Tried so far: Road 39 still builds to exactly the same files, and the site works with a pretend second road (`tests/two_roads.py`). **No real second road has gone through yet,** so expect small repairs in `build_strip.py`, `buildings.py` and `settle.py`, and put them in the scripts, not in a chat. `mly_signs.py` still knows only Road 39 and is replaced by the job "shop signs" (page 3).
