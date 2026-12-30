# 5. After an upload

One command, about a minute: `bash after_upload.sh` (another road: `ROAD=<id> bash after_upload.sh`)

It reads OSM fresh, compares it with the copy from before, and prints only: what is gone, shops missing a name, date, photo or address, shops outside a building, a floor that doesn't exist, the same name twice, points that moved, tags that disappeared. "Gone" and "tags changed" include edits he made in iD, so compare them with what was planned.

Then:
1. Buildings changed? `python3 check_upload.py <changeset>`.
2. Put new point ids in `DONE`, empty `FIXES`, build, publish (page 4). Do this once at the end of a side, not after every changeset.
3. Update the road's page, `roads/<id>.md`, in a few lines.

Outdoor kiosks may stand outside a building. Overpass can be hours behind; the job reads OSM's own API.
4. A new item in `todo.json`: `since` is the time of the OSM copy it was found in, in UTC, never a later or rounded-up time. An edit made before `since` doesn't take the item off the home page.

For a section (such as s198): `python3 check_section.py s198`, see its first lines. Remove an older point only if the street picture shows it isn't there; the mapper does it, from the list on the home page.
