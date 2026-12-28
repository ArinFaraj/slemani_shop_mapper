# Section 198: Ring Road at Galawezh

The trial for "someone else's Claude does a road": use only this repo, write down whatever was missing, and note at the end what share of the weekly Claude limit it took.

- **Go:** given on 26 Dec 2026, 23:18. Work with **section 198** of the claim map: 477 m, id `s198`, data in `data/s198/`.
- **Coverage: READY.** Both sides typically 5 days, front 24 days.
- **OSM around it** (`data/around_galawezh.json` of 26 Dec; fetch again on the day). Buildings already there along the section, with metres: left side 1165396032 (0 to 12), 1236083539 (16 to 110, commercial, 4 floors), 825114309 (214 to 227), 825114310 (227 to 247), 777694483 (390 to 395, a carpet shop); right side 777695119 (164 to 190), White Hotel 1583497367 (237 to 255, 8 floors). 1165396032 and 1236083539 touch a street by 1 to 2 m at its usual width. 13 older points without `check_date`, mostly hotels, none inside a building: offer the clean-up together with the shops. Keep clear of the grounds of مزگەوتی شێخ سەعیدی پیران, a park, a wall, SanMarket, and a power line with a tower.

## Signs: read (26 Dec 2026)
Gemini read all 124 cut-outs following `playbook/read-signs.md`; Claude compared every one with its sign. Result: `data/s198/read.json`, 56 shops: 49 sure, 7 not.
- 48 names marked "sure": 17 in Latin letters and 8 in Arabic all right; 23 in Kurdish right too, except for one letter (ر or ڕ) in two of them, 30 and 57. All 8 phone numbers right.
- Corrected: 20, 26, 30, 51, 57, 72. Still unreadable: 15 (only AHMAD), 42 (probably no shop), 50 (HOTEL NA...), 106.
- 21 and 25 are probably one café.

**Shops in the pictures that have no cut-out of their own,** to look up in the full photos (right side, metres along the section):
- the motel next to SASAN, about 117 m, in 67 and 68; name not readable yet
- مۆتێل ناریتا (Narita Motel), about 110 m, in the front photo right_02
- a restaurant under فندق النجوم, about 170 m, in 77 and 79, perhaps عبود
- فرۆشگای گەنجان, about 300 m, in 91 and 96
- the yellow tool shop (DeWalt, Bosch, Milwaukee), about 310 to 325 m, in 97 and 100; its own name isn't in the pictures
- the barber کنۆ, about 365 m, in 102 and 106
- the workshop with Kavo Parts, about 372 m, in 107
- at the very end, about 460 to 477 m, in 119, 123 and 124: LILAND HOTEL, مۆتێل ئیلیا, فەرشی ئارتین, AGT. They may belong to the next section.

## Next
1. **Describe the buildings** (`playbook/describe-buildings.md`), for Gemini: the photos are ready, 16 sheets in `data/s198/fronts/`. **Done 27 Dec:** Gemini's list checked against all 16 sheets and corrected, `data/s198/buildings_read.json` (marked `Claude:` in the notes). Still unsure: floors of the MADO tower, NASA, Kako, Marka and Halder; check when drawing.
2. **Draw the buildings: outlines ready (27 Dec 2026)**, 37 of them, in `data/s198/outlines.geojson`. Gemini read the walls, Claude checked them on the satellite picture. They're live on `section.html?s=s198`. **Next: the mapper checks and uploads,** first one small block.
   - The picture of the street fronts (`data/s198/front/`) moved one wall, right 20|21 from 306 to 307.8 m; the satellite picture agrees. Left 15|16 stays at 332.5 m.
   - Seen while checking Gemini's picture: the carpet showroom (left 22) seems to have a low wing of about 8 m towards the glass turret that isn't drawn; the corner shop at right 2 reaches about 2 to 5 m further south-west than the outline; wall right 19|20 may stand up to 1 m further north-east.
   - Guesses, to look at first: how deep right 2 is, and whether it is two buildings; the canopy left 14 (the satellite picture may be older); floors of the MADO tower, NASA, Kako, Marka, Halder.
   - The metres in `buildings_read.json` come from the signs and are up to 18 m off after 402 m on the right side. Use `outlines.geojson` for positions.
   - For the mapper to decide: OSM way 777695119 lies over two buildings (right 13 and 14), so neither is drawn; way 777694483, the carpet shop, is at 390 m but stands near 444 m.
3. Look up the shops listed above, and look for others without a Mapillary sign.
4. The Shops page, where the mapper compares every name with its sign, then the upload.
