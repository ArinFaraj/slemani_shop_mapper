# Galawezh (Ring Road, option 2, 407 m)

The trial for "someone else's Claude does a road": use only this repo, write down whatever was missing, and note at the end what share of the weekly Claude limit it took.

- **Go:** waits for Rawaz.
- **Section 198** on the claim map (477 m, which includes the 407 m below), reserved for Rawaz.
- **Line:** `next_road/options.json`, the entry with `"len": 407`. Box with 150 m around it: `45.3939 35.5761 45.4006 35.5813`.
- **Coverage (26 Dec 2026): READY.** Both sides typically 5 days, front 24 days. Best drives: 28 Jul, 15 Oct and 31 Oct 2026.
- **Signs:** 396 Mapillary store-sign points within 45 m, for an estimated 50 shops.
- **OSM around it** (`data/around_galawezh.json`, fetch again on the day): 8 buildings within 45 m. Mastura Hotel (way 1544831395) just touches a street at its usual width; two unnamed ones (1165396032, 1236083539) by 1 to 2 m. 13 older points without `check_date`, mostly hotels, none inside a building. Keep clear of the grounds of مزگەوتی شێخ سەعیدی پیران, a park, a wall, SanMarket, and a power line with a tower.

## Task 1: read the signs (for Gemini or another AI)
**In:** `data/s198/signs/sheet_01.jpg` to `sheet_11.jpg`: 124 numbered cut-outs. In each, the sign is close up on top and the front around it is below. The green line gives the number, the side of the road, the metres along it and the day of the photo. `data/s198/signs.json` has the same list with positions.
**Out:** `data/s198/read.json`, a list with one entry for every number, and nothing else changed:

```json
[{"no": 0, "shop": true, "name": "", "ku": "", "ar": "", "en": "", "tag": "", "floor": "0", "phone": "", "sure": false, "same_as": null, "note": ""}]
```

- `name`: the main name as on the sign, in its own script, and the same text again in `ku` (Kurdish), `ar` (Arabic) or `en` (Latin letters). Fill the others only if the sign shows the name in that script too.
- `shop`: false for advertising, brand logos (Mobil 1, Pepsi), traffic signs, delivery bags and building decoration. Then leave the texts empty and say what it is in `note`.
- `tag`: the OpenStreetMap type, such as `shop=car_repair`, `amenity=cafe`, `tourism=hotel`. Empty if neither the sign nor the window tells you. کوتاڵ is a fabric shop, `shop=fabric`.
- `floor`: street level is `"0"`, the floor above it `"1"`. Empty if you can't tell.
- `phone`: as on the sign, in the form `0770 123 4567`; several with `; ` between them. Every digit has to be readable, or leave it out.
- `sure`: true only if you can read every letter of the name. Otherwise write what you can read, use false, and say in `note` what is unclear.
- `same_as`: the same shop often shows in several cut-outs, sometimes from across the road. Fill in the clearest one and give its number here in the others.
- Take one sheet at a time, zoom in on each cut-out, and save after every sheet.

**Check:** `python3 check_reading.py s198` has to end with "the file is complete".
**Hand in:** a branch `s198-signs` and a pull request into `tools`.

## After that
1. A person compares every name with its sign. Doubtful ones are looked up in the full photo (`photo` and `other_photo` in `signs.json` are Mapillary ids).
2. Buildings (`playbook/2-buildings.md`), checked and uploaded by the mapper before any shop is shown.
3. Look for shops without a Mapillary sign, then the pages, then the upload.
