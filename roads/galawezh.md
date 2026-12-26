# Galawezh (Ring Road, option 2, 407 m)

The trial for "someone else's Claude does a road": use only this repo, write down whatever was missing, and note at the end what share of the weekly Claude limit it took.

- **Go:** waits for Rawaz.
- **Section 198** on the claim map (477 m, which includes the 407 m below), reserved for Rawaz.
- **Line:** `next_road/options.json`, the entry with `"len": 407`. Box with 150 m around it: `45.3939 35.5761 45.4006 35.5813`.
- **Coverage (26 Dec 2026): READY.** Both sides typically 5 days, front 24 days. Best drives: 28 Jul, 15 Oct and 31 Oct 2026.
- **Signs:** 396 Mapillary store-sign points within 45 m, for an estimated 50 shops.
- **OSM around it** (`data/around_galawezh.json`, fetch again on the day): 8 buildings within 45 m. Mastura Hotel (way 1544831395) just touches a street at its usual width; two unnamed ones (1165396032, 1236083539) by 1 to 2 m. 13 older points without `check_date`, mostly hotels, none inside a building. Keep clear of the grounds of مزگەوتی شێخ سەعیدی پیران, a park, a wall, SanMarket, and a power line with a tower.

## Signs: read (26 Dec 2026)
Gemini read all 124 cut-outs following `playbook/read-signs.md`; Claude compared every one with its sign. Result: `data/s198/read.json`, 56 shops, 50 of them sure or nearly so.
- 48 names marked "sure": 17 in Latin letters and 8 in Arabic all right; 23 in Kurdish right too, except for one letter (ر or ڕ) in two of them, 30 and 57. All 8 phone numbers right.
- Corrected: 20, 26, 30, 51, 57, 72. Still unreadable: 15 (only AHMAD), 42 (probably no shop), 50 (HOTEL NA...), 106.
- 21 and 25 are probably one café.

**Shops in the pictures that have no cut-out of their own,** to look up in the full photos (right side, metres along the section):
- the motel next to SASAN, about 117 m, in 67 and 68; name not readable yet
- a restaurant under فندق النجوم, about 170 m, in 77 and 79, perhaps عبود
- فرۆشگای گەنجان, about 300 m, in 91 and 96
- the yellow tool shop (DeWalt, Bosch, Milwaukee), about 310 to 325 m, in 97 and 100; its own name isn't in the pictures
- the barber کنۆ, about 365 m, in 102 and 106
- the workshop with Kavo Parts, about 372 m, in 107
- at the very end, about 460 to 477 m, in 119, 123 and 124: LILAND HOTEL, مۆتێل ئیلیا, فەرشی ئارتین, AGT. They may belong to the next section.

## Next
1. **Describe the buildings** (`playbook/describe-buildings.md`), for Gemini: the photos are ready, 16 sheets in `data/s198/fronts/`. Result: `data/s198/buildings_read.json`.
2. **Draw the buildings** from that list (`playbook/2-buildings.md`): only 7 along the section are in OSM. Checked and uploaded by the mapper before any shop is shown.
3. Look up the shops listed above, and look for others without a Mapillary sign.
4. The Shops page, where the mapper compares every name with its sign, then the upload.
