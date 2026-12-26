# 1. Choose the road and fetch

- Section of 500 m or less, between side streets, both sides filmed in 2026. Look at the newest windscreen photos for roadworks before ranking.
- Next, on Rawaz's go: Ring Road option 2 (Galawezh, 407 m, about 50 shops), then 5, then 1. Numbers: `next_road/options.json` and the project's `next-road-options` document.
- **Before drafting anything, get all of OSM around the road** (Rawaz, 26 Dec 2026): `bash fetch.sh "osm shops and streets" "<west south east north>" "<road name>"`, with 150 m to spare on each side. It saves `data/around_<road name>.json` with every building, street, wall, park, power line, point and relation, straight from OSM. On Road 39 only buildings and shops were kept at first, so corner buildings ended up in side streets and one block ran into the outline of the Bakhtyari Mosque.
- Jobs: `bash fetch.sh "<task>" "<box: west south east north>" "<ids>"`, then `git pull`. Tasks: store signs, dashcam photos list, iphone photos list, osm shops and streets, building footprints, end of a drive, look up photos, photos, sign crops, street signs, playback photos.
- **Shop signs come out of Mapillary's API first** (page 3, part A), before any street picture. Galawezh already has 396 store-sign points within 45 m of the road (`data/city_store_signs.json`), for an estimated 50 shops.
- Pick the newest side-facing drive of each side, not the sharpest one. A drive on the far carriageway shows upper floors better.
- Street picture: `reconstruct.py` (COLMAP, 25 to 30 min on 2 cores), `facade_strip.py`, `join_strips.py`. Dashcam: use the top 56% of the photo, lens in `data/dash_lens.json`. iPhone wide lens fixed at 822 px.
- `captured_at` of dashcam photos is local time stored as UTC. iPhone times are real UTC. Dashcam positions are 5 to 10 m off along the road.
- Autumn 2025 photos: some fronts are hidden by election banners. Use 2026 photos there.
- **At the start, list the older OSM points on the road without `check_date`,** so the clean-up goes out together with the shops.

## Still tied to Road 39 (first job for the second road)
Make the road a setting in `buildings.py`, `drafts_geojson.py`, `address39.py`, `shop_views.py` and `mly_signs.py`, and give the site a road menu: today it knows only `data.json` (north) and `south/data.json` (south).
