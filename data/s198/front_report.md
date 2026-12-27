# Front picture of section 198: Gemini's report with Claude's corrections (27 Dec 2026)

## What was changed after the check
Pins now in `pins.json`. Kept from Gemini: `l2/1` -4, left 131.9, 179.3, 333.1, 388.1, 455.9, right 101.1, 151.1, 278.1, 351.9, 427.5, 458.8. Changed or added:
- `r1/0` moved by -9.9; right 54.5 taken out (it was a seam between two photos, not the corner of Dunya Decor) and replaced by right 32.8 (wall between Dunya Decor and the house, a clear roof edge on the satellite picture) and 54.7 (end of Dunya Decor).
- right 89.3 (low corner of Starsky), 255.1 (White Hotel, in OSM), 319.7 (yellow tool shop | tall carpet shop) and 405.5 (café building | Marka).
- left 110 (end of the mall, in OSM), 123.6 (low corner of Hotel Rawand), 412 and 421.1 (pavilion and glass turret).

Walls Gemini called wrong: right 20|21 is wrong indeed (now at 309 m at the front, not 311.2). Right 2|3 is right. Right 19|20 and 8|9 are at most 1 m off on the satellite picture, not 2.4 m.

Still weak: the canopy left 18 begins 9 m too early, because it hangs out towards the road; the glass turret left 21 shows twice; right 2 reaches 5 m past its box.

---

# Front picture report — s198 (Malik Mahmud Ring Road, Galawezh)

## 1. Pins and moved pieces

### Moved pieces (`move`)
- **`l2/1`: `-4.0` m** — In the initial unpinned render, the `l2/1` piece (covering `L4`–`L8`) sat several metres high along the road relative to the map outlines. Moving `l2/1` by `-8.0` m caused `L8` (فندق قصر السلطان) to appear twice across the `l2/1`–`l2/2` join (at `184–190` m). Moving `l2/1` by `-4.0` m eliminated the duplication at the join and brought `L8`'s right corner cleanly to `179.0` m (vs. `179.3` m on the map).

### Left side pins (`left`)
- **`[137.5, 131.9]` (map 131.9 m):** Clear vertical wall between the 5-floor HOTEL RAWAND (`L4`) and the 3-floor A to Z commercial building (`L5`).
- **`[179.0, 179.3]` (map 179.3 m):** Clear high-metre outer corner of the 7-floor فندق قصر السلطان (`L8`).
- **`[339.0, 333.1]` (map 333.1 m):** Clear gap/wall between the 1-floor BINAIY MOTOR OIL / وەگۆڕی بینایی building (`L15`, ends 332.9 m) and the 2-floor BSB building (`L16`, starts 333.3 m).
- **`[388.5, 388.1]` (map 388.1 m):** Clear high-metre outer edge of the BINAIY OIL fuel-station canopy (`L18`).
- **`[457.0, 455.9]` (map 455.9 m):** Clear high-metre outer corner of the 1-floor فەرش و کومبار بینایی showroom (`L22`).

### Right side pins (`right`)
- **`[60.3, 54.5]` (map 54.5 m):** Clear high-metre outer corner of the 2-floor dark vertical-slatted building (`R3`), where it meets the open gap.
- **`[101.8, 101.1]` (map 101.1 m):** Clear vertical wall and height step between the 7-floor HOTEL STARSKY (`R5`) and the 5-floor pale green/white مۆتێل ناریتا (`R6`).
- **`[151.0, 151.1]` (map 151.1 m):** Clear vertical wall and façade change between the blue-glass موتیل هەڵدێر / دیکۆراتی ئەسەر (`R11`) and the silver/pinkish مۆتێل برایان (`R12`).
- **`[278.5, 278.1]` (map 278.1 m):** Clear height and façade step between the 1-floor SARAY / شازادە retail building (`R17`) and the tall MADO commercial building (`R18`).
- **`[351.3, 351.9]` (map 351.9 m):** Clear height and façade step between the 6-floor مۆتێل هەرمێ / هۆم کارپێت (`R23`) and the 2-floor dark grey "کتو" building (`R24`).
- **`[424.7, 427.5]` (map 427.5 m):** Clear vertical wall between the 5-floor MARKA MOBILYA building (`R28`) and the 6-floor موتيل لندن بريدج (`R29`).
- **`[456.8, 458.8]` (map 458.8 m):** Clear height and colour step between the 8-floor terracotta مۆتێل ناسا / eco (`R30`) and the 1-floor black فەرشی یاس showroom (`R31`).

## 2. Walls that look wrong in the outlines (left unpinned)

- **`R2` | `R3` (high certainty):** The outline places this wall at `32.8 m` (marked `GUESS`). Both outer edges of the pair (`R2` low edge at `12.3 m` and `R3` high edge at `54.5 m`) align closely with their yellow boxes, while the actual vertical wall between the 3-floor beige building (`R2`) and the 2-floor dark vertical-slatted building (`R3`) sits at **`~36.7 m`** (~3.9 m higher than the outline).
- **`R20` | `R21` and `R19` | `R20` (high certainty):** The outlines place `R19|R20` at `297.1 m` and `R20|R21` at `307.2 m` (`R20` and `R21` marked `GUESS`). Both surrounding confirmed walls (`R18|R19` at `288.6 m` and `R21|R22` at `319.5 m`) fit their boxes within ~0.5 m, yet the wall between the tall Qalli / قالی building (`R20`) and the yellow DeWalt/Milwaukee/Bosch shop (`R21`) is visibly at **`~311.2 m`** (~4.0 m higher), and the wall between the dark grey فەرش و کومبار shop (`R19`) and `R20` is at **`~299.5 m`** (~2.4 m higher).
- **`R8` | `R9` (moderate-high certainty):** The outline places this wall at `125.7 m` (`R9` marked `GUESS`). Adjacent walls `R7|R8` (`117.3 m`) and `R10|R11` (`142.6 m`) align cleanly, while the wall between the 4-floor grey horizontal-slat building (`R8`) and the 2-floor white/grey building (`R9`) appears at **`~128.2 m`** (~2.5 m higher). The `R9|R10` wall (`133.6 m` in the outline) also appears slightly higher at **`~135.0 m`** (~1.4 m higher).

## 3. Weak places in the stitched pictures

### Left side
- **`105–123 m` (outside outlines, already in OSM):** The large arched beige/glass building shows a seam repetition where piece `l1/1` meets `l2/1`.
- **`306–312 m` (`L14`):** The tall gas-station sign ("Nissan / تو") is duplicated across the `l2/2`–`l2/0` piece join / canopy depth mismatch.
- **`352–360 m` (`L18`):** The cantilevered/angled BINAIY OIL fuel-station canopy projects past the low-metre yellow box edge (`359.7 m`).
- **`418–427 m` (`L21`–`L22`):** The cylindrical glass staircase tower (`L21`) is shown twice across a photo seam, and the angled showroom front of `L22` (فەرش و کومبار بینایی) extends left into `L21`'s box (`~427–456 m`).
- **`161–179 m` (`L8`):** The very top parapet/roofline of the 7-floor فندق قصر السلطان is slightly clipped at the top edge of the frame.

### Right side
- **`20–33 m` (`R2`) and `~62 m`:** Tree foliage partially hides the upper middle of `R2`; a dark pole stands in front of the gap around `62 m`.
- **`87.5–89.3 m` (`R5`):** Because of the ~1.12× stretch between the `54.5 m` and `101.1 m` pins across the wide open gap, `R5`'s low-metre corner sits ~1.8 m below the `89.3 m` yellow line.
- **`255–257.5 m` (`R17`):** The neighbouring curved corner of the White Hotel (outside our outlines) intrudes ~2.4 m past `255.1 m` into the low-metre end of `R17`'s box.
- **`280–298 m` (`R18`–`R19`):** A street light pole cuts vertically across `R18` (MADO) near `282 m`, and tree foliage partially obscures `R19` near `295 m`.
- **`360–375 m` (`R25`):** Ground-floor storefronts are partially blocked by parked vehicles and a dark canopy overhang.
- **`89–117 m` (`R5`, `R7`) and `405–459 m` (`R28`, `R29`, `R30`):** Upper roof edges of the tallest 6–8 floor hotels/buildings are slightly clipped at the top of the strip.

## 4. Boxes not matched with a building

None — all 13 left-side boxes (`L4`–`L8`, `L13`–`L16`, `L18`, `L20`–`L22`) and all 24 right-side boxes (`R2`–`R3`, `R5`–`R12`, `R17`–`R25`, `R27`–`R31`) were matched to their corresponding buildings in `buildings_read.json` and visually verified in `/tmp/f_s198/look/`.

## 5. What was not done or could not be seen

- No outlines, scripts, or camera solutions were modified, and no part of any image was retouched or filled in.
- Ground-floor entrances behind parked cars (notably around `R25` at `360–375 m` and parts of `R19`–`R21`) and building tops clipped by the camera field of view (`L8`, `R5`, `R7`, `R28`–`R30`) could not be seen in full.
- Parts of the road outside the 37 outline boxes (existing OSM buildings such as `0–123 m` and `180–288 m` on the left, and `160–255 m` on the right) were checked for join continuity but not pinned individually because they have no yellow outline boxes.
