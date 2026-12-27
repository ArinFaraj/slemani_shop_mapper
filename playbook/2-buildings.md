# 2. Buildings

**New roads: `draw-buildings.md`** (27 Dec 2026). Any AI reads walls off a metre grid on the satellite picture, `draw_outlines.py` draws them. No token. Then `front-picture.md`: the street picture for the mapper, which also checks the walls. Points 3 and 5 below are how Road 39 was done.

**Finish this step in OSM before showing the mapper any shops.** Rawaz found it much faster this way (26 Dec 2026). On the south side of Road 39 he uploaded 123 shops within an hour of his last building changeset. On the north side shops came first, and points and outlines had to be corrected against each other afterwards.
- The order for the mapper: check all buildings, both sides; upload; `check_upload.py` clean; then the shops page.
- Meanwhile, cut out and read the signs (page 3, parts A and B), so the shops are ready when the buildings are done.
- Place each shop inside its uploaded building, with a floor that building really has, before the page is opened.

1. Have the buildings described first: `bash fetch.sh "front photos" "" "198"` (needs "shop signs" before it), then `playbook/describe-buildings.md`, which any AI can do. It gives the order, floors, colours and shops of each building; the outlines are drawn from it.
2. Plan with `data/around_<id>.json` open: which buildings are mapped already, where each side street really runs and how wide it is, and which walls, mosques, schools, parks, parking areas, power lines and points a new outline would touch. List every clash. If something mapped looks wrong, show the mapper a picture and let them decide; don't squeeze the building around it silently.
3. Widths come from the street picture (70 px per metre), one back line per block from Mapbox. Neighbours touch and share their corner points. Upper floors may stick out over the pavement; that isn't the wall.
4. Count floors on windscreen photos 25 to 35 m before the building, ground floor included.
5. Roofs lean in the satellite picture. Never trace a roof. On Road 39 with Mapbox: about 1.8 m west and 0.5 m north per floor, and more for shop buildings with a tall ground floor (about 0.53 m per metre of height). Measure again on a new road.
6. Check before the mapper sees anything, against everything in `around_<id>.json`: no overlaps, no loose walls, every building outside the drawn road (`fix_roads.py`, function `gap`: 8 m wide for secondary, 7 tertiary, 6 residential, or `width`/`lanes`), corner buildings against the side streets, and every gap between drafts looked at in the photos.
7. Tags: `building=*`, `building:levels`, `building:colour` (one main colour), `addr:street`, and a `note` saying where it is between which side streets (`osm_notes.py`). No made-up `name`.
8. Upload whole blocks, never single buildings next to gaps. Then `python3 check_upload.py <changeset>` and `python3 settle.py`.
