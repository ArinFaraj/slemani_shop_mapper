# Section 291 — Street Front Picture Report

## 1. Pins

### Piece moves (`move`)
- `l1/0`: `-9.5` — the entire left-side piece (0–199 m) stood ~9.5 m too high along the road (every front from L3 through L12 was shifted +8 to +10.5 m).
- `l1/1`: `-7.0` — aligns the left corner of L14 (curved glass corner of the OASIS / زانا غاز building) with its yellow box at 208.5 m.

### Left wall pins (`left`, coordinates after `move`)
- `[49.1, 49.1]` — wall between L4 (white 3-floor commercial building with red "کۆمپانیای عەلی" sign) and L5 (7-floor grey/glass tower).
- `[106.0, 107.5]` — wall between L7 (6-floor beige Motel Melad with balconies) and L8 (6-floor dark-grey concrete construction shell with scaffolding).
- `[169.0, 168.2]` — wall between L11 (3-floor blue-tinted glass VENA HOME / PERDE building) and L12 (3-floor matte-black commercial building).

### Right wall pins (`right`)
- `[5.5, 0.0]` — wall between R1 (curved glass building, فرۆشگای کاس) and R2 (big red board, کۆمپانیای اسماعیل طیفور).
- `[44.0, 39.5]` (Gemini: 39.0; the outline has moved since) — wall between R4 (2-floor orange VOGA Decor building) and R5 (tall 7-floor dark-grey/blue-glass MOTEL JULYA tower).
- `[75.5, 75.0]` — left corner of R7 (1-floor dark-brown کاشی ئەسفەهان tile showroom) at side street 126-58.

## 2. Walls that look wrong in the outlines
- **Right R5 / R6 wall (MOTEL JULYA / موتيل أناقة):** In `outlines.geojson`, the dividing wall is at **52.5 m**, while in the picture the wall between the 7-floor dark-grey Motel Julya tower (R5) and the 4-floor beige Motel Anaqa / ABSOLUT building (R6) stands at **~50.5 m** (~2.0 m lower). The neighbouring walls on both sides fit well (R4/R5 at 39.0 m is exact; R6/R7 at 62.0 m is at ~61.3 m; R7 left corner at 75.0 m is exact; combined R5+R6 width is 22.3 m vs 23.0 m in the outlines). Left unpinned. **Certainty: medium-high** (likely roof lean/shadow on the 7-floor R5 tower in the satellite imagery).

## 3. Weak places
- **Left 85–92 m (L7 left upper half):** Tree branches obscure the upper-left part of Motel Melad; the ground-floor corner (iCenter) is visible and fits within 0.5 m.
- **Left 131–138 m (L8 right corner):** Angled/curved corner with scaffolding extends slightly past the 131.0 m outline edge into side street 142-80.
- **Left 145–165 m (L10–L11):** Dense roadside trees obscure much of the upper facade of Linz Hotel (L10) and VENA HOME / PERDE (L11), though the ground-floor walls and VENA HOME / PERDE signs are clear.
- **Left 195–208.5 m (`l1/0`–`l1/1` join at L12 right edge / side street 142-78):** L12's matte-black front stretches past its 195.0 m outline edge to ~203 m, and a `l1/1` splice at 203–208.5 m inserts a sliver of L14 ("HAVDS / HUSKY") inside the side-street gap before L14's curved glass corner starts cleanly at 208.5 m.
- **Left 208.5–212.1 m (L14):** Partial photo coverage (~21% black at top/edge of frame in front of L14 at the section end; most of L14 lies past 212 m).
- **Right 31.5–35.0 m (inside R4, VOGA):** A single 3.5 m photo from `r2/0` (`1580468790254659`) intrudes into `r1/0`, showing a slanted strip of MOTEL JULYA / TOVANA (R5) in the middle of the orange VOGA facade (R4). Moving `r2/0` to hide it would misalign R13 (115.3–125.6 m), which fits within ~1 m.
- **Right 131–162 m (gap R14, R15, R16):** A parked black SUV and roadside trees block most of the lower fronts, and the top of the frame cuts off the upper storeys of R15 and R16 (~12% no photo in front of R16).
- **Right 162–212 m (R17–R21):** Completely black/missing (100% no photo in front of R17–R21). `views.json` has only 1 photo in 160–180 m and 2 unsolved photos in 180–200 m; `cameras.json` has no solved cameras between 169 m and 216 m, and `r1/1` / `r2/1` (216–268 m) have zero front hits.

## 4. Boxes you couldn't match with a building
- **Right R15 (142–153 m) and R16 (153–162 m):** Blocked by a black SUV and trees, with upper floors cut off above the frame.
- **Right R17 (162–171 m), R18 (171–181 m), R19 (181–192.5 m), R20 (192.5–203 m), and R21 (203–211 m):** Completely missing/black in the strip due to absent solved camera coverage between 169 m and 216 m.

## 5. What you didn't do or couldn't see
- Could not check or align R15–R21 on the right side (142–211 m) because of SUV/tree obstruction (142–162 m) and missing solved cameras in `cameras.json` (162–212 m).
- Did not modify `outlines.geojson`, any scripts, or re-solve `cameras.json`.

## Claude's check, 29 Dec 2026
- The picture can be made again exactly from the pins, and the left side stands right. L12 (the black building) is probably newer than the satellite picture; its right edge can't be judged from this picture.
- **Right 5|6: Gemini was right.** The strip beside a roof on the satellite picture is its side wall, not roof. Moved from 52.5 to 51.6 m, 6|7 from 62.0 to 60.4 m.
- **Missed in the report: right 9 to 12.** Grand House stood in the box of the house, the tower partly in the box of Grand House. Outlines corrected: 85.1 | 89.2 | 94.4 | 105.3 | 115.3 m.
- The tower and the sign TYTAN / نەژاد show partly twice, by about 3.5 m, between 98 and 114 m.
- R17 to R21 have no photo here, so their walls come from the satellite picture alone. Whether the strip at about 191 m belongs to R19 or R20 is open.

## The right side from 128 m, and the rest of the block, 30 Dec 2026 (Claude)
- Cause of the black stretch: the job took days that Mapillary had not placed between 163 and 212 m. Reported correctly above by Gemini.
- 128 to 255 m come from single photos of 15, 21 and 22 July 2026: `front_gap_right.json`, `front_gap.py`. **Run it again after every `front_picture.py`.** Right of 212 m the photos were placed from walls seen in several of them, held at R11 to R13 and at the corner of the last building. **No wall of R15 to R24 was used**, and all of them fit within 3 m, most within 1.5 m.
- **My first version of the same day was wrong.** It took R21 for the white tower and pinned it there, so everything from R16 on was named one building too far. Rawaz noticed it, because the section stopped in the middle of the block. Never pin the thing you want to find out.
- R15 Olio Cafe with the green board, R16 the blue board, R17 white front (BINA, now دەریا), R18 Kamal Store, R19 curved glass front with the motel's sign, R20 white tower, R21 low building ئۆرمان وود, R22 tower تەلاری بڕایان, R23 BuildTech, R24 Life Kitchen, R25 Qaya Energy, then the side street.
- How it was settled: R25 is the only roof with solar panels, on the corner of the next side street, in the photos and on the satellite picture. Counting back from there gives R21 as the low building.
- The section now goes to the end of the block, 255 m: R22 to R25 and nine shops are new. On the left L14 is the last building; after it open ground.
- Not certain: floors of R18, R19, R20, R22 to R25. R22 to R25 were read on a screenshot of the Mapbox picture, to about 1 m.
