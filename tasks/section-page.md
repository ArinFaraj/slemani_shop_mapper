> **Done on 27 Dec 2026.** `section.html` is live. Kept as the description of what the page has to do. Added since: the tag `note` with the location, a check for crossed or overlapping outlines, reading OSM once more at the moment of sending.

# Task: one page on which a mapper checks and uploads the buildings of any section

For Gemini or another AI. You write **one new file, `section.html`**, and nothing else. It's built once. After that it serves every section of the city: a new section only needs its data file, no AI and no new code.

Why not `buildings.html`? That page belongs to Road 39. It needs a stitched street picture and only knows rectangles. Read it to see how things are done here, but don't change it.

## Data
`section.html?s=s198` loads `sections/s198.geojson`. That's a copy of `data/s198/outlines.geojson` on `tools`, so develop with that file. One polygon per building, on the ground, `[lon, lat]`. Neighbours share their corner points exactly. Properties:

| Property | Use |
|---|---|
| `id` | our label, such as `L4`. Only on the page, never in OSM |
| `building`, `building:levels`, `building:colour` | OSM tags. `building:levels` only if `levels_sure` or if the mapper has confirmed it |
| `board` | the name on the building itself. Suggest it as `name`; the mapper decides |
| `guess`, `levels_sure` | `guess` true or `levels_sure` false: show in amber, to look at first |
| `remark` | show it to the mapper, not for OSM |
| `photos` | Mapillary photo ids, the wide one first. The first goes into the tag `mapillary` |

## What the mapper does
On an iPad or iPhone, by touch, in few steps:
1. Sees all buildings on a satellite picture: blue good, amber look here, green ready, grey in OSM.
2. Taps one. A card shows its front photo (Mapillary embed, as in `buildings.html`), type, floors, colour, name, remark. All can be changed.
3. Drags a corner if it's off. **A shared corner moves in both buildings.** Undo.
4. "Looks right" or "Leave out". "All good ones are right" for the blue ones together.
5. Uploads everything that's ready, after a summary with an editable comment.

Work is kept in this browser (`localStorage`, key `ssm_section_<id>`, in try/catch) and survives a reload.

## Rules for the upload
Read `send`, `change`, `api` and `readOsm` in `buildings.html` and keep to how they work.
- **No login code.** Use the token `buildings.html` stores (`localStorage`, `ssm_osm_token`, same address). None there, or OSM answers 401: say "Log in on the Road 39 page first" with a link to `buildings.html`. Never show, print or send the token anywhere but `api.openstreetmap.org`.
- Right before uploading, read OSM again. A building that overlaps an existing one by more than 0.5 m2 is held back and named.
- **Only create.** Never modify or delete anything that's in OSM.
- One node for each shared corner. Use an existing building corner within 0.3 m instead of a new node.
- Tags: `building`, `building:levels`, `building:colour`, `mapillary`, and `name` if the mapper kept it. No other tags.
- One changeset, at most 60 buildings, `created_by=Slemani Shop Mapper`, `source=Mapillary;Mapbox Satellite`. After success remember the way ids, so nothing goes up twice. If the connection drops halfway, tell the mapper to look at their OSM history first.
- Every text from data or OSM is escaped before it goes into the page.

## Look
Same dark style and buttons as `buildings.html`. Leaflet from the same address as there. Satellite pictures through `mapbox.js` (`MBX.layer`), with Bing as the fallback, as there. A roof shows about 0.42 m further west per floor than its walls on Mapbox in this section, so offer "On the roofs" and "As in OSM". Load no other scripts.

## Test, and say what you couldn't test
Replace `fetch` to `api.openstreetmap.org` with a pretend OSM. **Never test against the real one.** Show the results of these:
1. All 37 buildings load, amber where they should be.
2. Moving a shared corner moves both buildings.
3. The change file for left 4 to 8 has each shared corner once, and only `<create>`.
4. A pretend OSM building over L4: L4 is held back, the rest goes up.
5. After an upload and a reload, nothing is offered twice.
6. No token: no upload, a clear message.
7. It works in a window 390 px wide.

**Hand in:** `section.html`, the results above, and what you didn't test. Somebody else reads the code and tries it before it goes live, because it writes to OpenStreetMap under a real person's name.
