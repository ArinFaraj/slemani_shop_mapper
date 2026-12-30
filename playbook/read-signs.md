# Read the signs of a section (for Gemini or another AI)

Where it says `198`, use the number of your section.
**In:** `data/s198/signs/sheet_01.jpg`, `sheet_02.jpg` and so on: numbered cut-outs, twelve on a sheet. How many there are differs from section to section. In each, the sign is close up on top and the front around it is below. The green line gives the number, the side of the road, the metres along it and the day of the photo. `data/s198/signs.json` has the same list with positions.
**Out:** `data/s198/read.json`, a list with one entry for every number, and nothing else changed:

```json
[{"no": 0, "shop": true, "name": "", "ku": "", "ar": "", "en": "", "tag": "", "floor": "0", "phone": "", "sure": false, "same_as": null, "note": ""}]
```

- `name`: the main name as on the sign, in its own script, and the same text again in `ku` (Kurdish), `ar` (Arabic) or `en` (Latin letters). Fill the others only if the sign shows the name in that script too.
- `shop`: false for advertising, brand logos (Mobil 1, Pepsi), traffic signs, delivery bags and building decoration. Then leave the texts empty and say what it is in `note`.
- `tag`: the OpenStreetMap type, such as `shop=car_repair`, `amenity=cafe`, `tourism=hotel`. Empty if neither the sign nor the window tells you. کوتاڵ is a fabric shop, `shop=fabric`.
- `floor`: street level is `"0"`, the floor above it `"1"`. Empty if you can't tell: never put `"0"` as a guess. Hotels and motels are often upstairs.
- `phone`: as on the sign, in the form `0770 123 4567`; several with `; ` between them. Every digit has to be readable, or leave it out.
- `sure`: true only if you can read every letter of the name. Otherwise write what you can read, use false, and say in `note` what is unclear.
- `same_as`: the same shop often shows in several cut-outs, sometimes from across the road. Fill in the clearest one and give its number here in the others.
- Can't read a sign, or one digit of its phone? Open its other views before you leave it open: `data/s198/sign_views/<number>_*.webp`, days in `sign_views.json`. Check that it's the same sign; now and then a neighbour's is among them.
- Take one sheet at a time, zoom in on each cut-out, and save after every sheet.

- **Then look at every sheet in `data/s198/fronts/`** (each place about 20 m apart, with newer photos of the same fronts):
  - **Still there?** The day is above each picture. If a newer photo shows another shop in that front, the newer one goes into the entry. If the shop is gone and nothing new can be read, `"shop": false`, and say so in `note`.
  - **Better to read?** A name marked not sure is often clear there. Zoom in before you leave it open.

**Check:** `python3 check_reading.py s198` has to end with "the file is complete".
**Save:** as `next_step.py` says.

**Learned from the first section (Gemini, 26 Dec 2026):**
- Also look at the picture around the sign. Neighbouring shops without a cut-out of their own were missed. Write each one at the end of the `note` of the cut-out it stands beside, after the word `MISSED:`, such as `MISSED: barber to the left, red board, name not readable`. The next step takes them from there; what stands only in the chat is lost.
- ر and ڕ are easy to mix up: look for the small mark under the letter.
- A line that only says what the shop does ("car rental") is not a name.
- One name can run across an emblem in the middle of the board. Read the whole board before you cut it in two.

**Learned from section 291 (Gemini, 28 Dec 2026):** 20 of its 23 names marked "sure" were right. One was misread (ماک لاند as های لاند), and two shops were gone: their cut-outs were from autumn 2025, and the fronts of July 2026 showed the new names. Four of the eight unsure ones could be read or put right from the front sheets. کومبار (carpet) or کاشی (tiles) alone is what is sold, not a name.
