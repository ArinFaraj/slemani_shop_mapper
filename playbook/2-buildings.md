# 2. Buildings

1. Widths come from the street picture (70 px per metre), one back line per block from Mapbox. Neighbours touch and share their corner points. Upper floors may stick out over the pavement; that isn't the wall.
2. Count floors on windscreen photos 25 to 35 m before the building, ground floor included.
3. Roofs lean in the satellite picture. Never trace a roof. On Road 39 with Mapbox: about 1.8 m west and 0.5 m north per floor, and more for shop buildings with a tall ground floor (about 0.53 m per metre of height). Measure again on a new road.
4. Check before he sees anything: no overlaps, no loose walls, every building outside the drawn road (`fix_roads.py`, function `gap`: 8 m wide for secondary, 7 tertiary, 6 residential, or `width`/`lanes`), corner buildings against the side streets, and every gap between drafts looked at in the photos.
5. Tags: `building=*`, `building:levels`, `building:colour` (one main colour), `addr:street`, and a `note` saying where it is between which side streets (`osm_notes.py`). No made-up `name`.
6. Upload whole blocks, never single buildings next to gaps. Then `python3 check_upload.py <changeset>` and `python3 settle.py`.
