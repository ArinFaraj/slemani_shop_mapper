# Front picture report: s588 (Malik Mahmud Ring Road)

## 1. Pins (`data/s588/pins.json`)
- **`move: {"r2/0": 31.0}`** — without this move, `r2/0` sat ~31 m toward lower metres: Shekhan Mall (`R7 3`) appeared at `135–232 m` instead of its satellite span `169–262 m`, and the water tower appeared at `250 m`. Shifting `r2/0` by `+31.0 m` puts Shekhan Mall's west wall (`بالەی شار` corner) cleanly at `169 m` and east wall (`صيدلية` / `دیکۆراتی دیار` corner) cleanly at `262 m`.
- **`right: []`** — no wall pins needed; `r2/0` aligns `R5 4` (`~130–149 m`), side street `116-82` (`~155–165 m`), and `R7 3` (`169–262 m`) to the map.
- **`left: []`** — not stitched (see weak places / `stuck.md`).

## 2. Walls / outlines to check in OSM
- **`right 3` (curved dark-grey 3-story building) vs `right 4` (`912494686`, `suli smile center`):** zoomed checks of `right_000.jpg` and `right_070.jpg` show `right 3` spans roughly **`63–101 m`** (~38 m wide) and the 7-story tower (`Suli Smile Center`) sits at **`101–128 m`**, while OSM's existing outlines `911571963` (`shexan pharmacy`, `71–86 m`) and `912494686` (`suli smile center`, `80–93 m`) sit ~20 m further west. Left unpinned (`right 3` trimmed to `59–77 m` in `outline.json` only to clear the 4 m² overlap with `912494686`) so the mapper can confirm all three walls (`right 3`, `right 4`, `right 5`).
- **Missed blurry sign noted on `right_070.jpg`:** there is an additional clinic sign above `Suli Smile Center` (floor 3/4) on the 7-story tower; too blurry to read verbatim, flagged for the mapper.
- **`right 7` (`SHEKHAN MALL`) vs `912494685` (`Planet Gym`) and `911571485`:** on both Mapbox satellite and the street picture, Shekhan Mall is one continuous 3-story facade from `169 m` to `262 m`. Marked both OSM ways in `wrong_osm` for the mapper to merge/adjust.

## 3. Weak places
- **Right side `~101 m`:** join between `r1/0` and `r2/0` (`move: +31.0 m`) creates a minor seam beside `SHAR CRISTAL` / the 7-story tower.
- **Sky glare & cutout:** vertical sun-glare streaks come from the raw drive photos, and a stair-stepped black cutout above `R7 3` (`180–220 m`) occurs where the closer camera angle clipped the sky above Shekhan Mall.
- **Right side `~174 m`:** vertical advertising billboard pole partially obscures the west end of Shekhan Mall (`بالەی شار`).
- **Right side `~262–276 m`:** open corner with water-tower pole; buildings further east lie past the end of section 588.

## 4. Left side not stitched (`stuck.md`)
- `front_strip.py s588 left /tmp/photos` fails with `ValueError: array of sample points is empty` because both left-side buildings (`893366576` and `893366575`, Shar Hospital behind the retaining wall) already exist in OSM, so `outlines.geojson` has no `left` features. `cameras.json` has full left-side camera poses (`l1/0: 27`, `l2/0: 33`, `l2/1: 5`, `l3/0: 40`).

## 5. What I didn't do / wasn't sure about
- `cameras.json` is kept untouched from `origin/tools` (GitHub Actions CPU run: `l1/0: 27`, `l2/0: 33`, `l2/1: 5`, `l3/0: 40`, `r1/0: 45`, `r2/0: 54`).
- Provisional `lean` `[0.5, 0.0]` in `outline.json` should be verified on the tall `right 4` tower in iD.

## 6. Made again by Claude, 30 Dec 2026 (replaces 1, 2 and 4)
- **`move: {"r1/0": -14.0, "r2/0": 42.0}`:** with +31 m and 0, about 20 m were missing at 101 m: the front of دەرمانخانەی شێخان and half of the grey tower. The GPS of both drives, side street 116-78, the photo 1889619339045720 and the roofs on the satellite picture agree with the new values.
- **`depth: {"r2/0": -8}`:** the script's own guess of the distance jumped between -4 and -18 m, so signs showed twice.
- **Pins:** 47.3 to 49.0 (west corner of the curved building, at side street 116-78), 93.0 to 92.3 (curved building / grey tower), 138.0 to 141.0 (Suli Smile building / terracotta building), 173.0 to 172.5 and 268.0 to 268.3 (both ends of Shekhan Mall). The wall between the two towers wasn't pinned and still fits within 1.5 m.
- **Buildings:** the tall part is two buildings, R4 (grey, blue glass) and R5 (Suli Smile Center). R3 is 43 m wide. R8 (mall) is 20 m deep.
- **Left side:** made now. `front_strip.py` takes OSM's buildings or a plain line where nothing new is drawn (`front: {"left": 45}`, the wall).
