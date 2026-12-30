# Prepare the shops of a section (for Gemini or another AI)

The last step before a mapper takes over. Where it says `s198`, use your section. **A script makes the list; you compare it with the photos and fill the gaps.** The buildings don't have to be in OpenStreetMap yet: the points stand in your own outlines.

**In:** `read.json`, `buildings_read.json`, `outlines.geojson`, the sign sheets in `data/s198/signs/`, the front sheets in `data/s198/fronts/`.
**Out:** `data/s198/shops_checked.json` and `data/s198/shops_report.md`.

## 1. The draft
`python3 next_step.py 198` has made it (or `python3 section_shops.py draft s198`). It put every shop in its building, merged signs of the same shop, added the address, the newest day a photo shows it, and an older OpenStreetMap point if the name fits.

## 2. Compare every shop with its sign
`signs` gives its numbers on the sign sheets.
- **Letter by letter,** Kurdish and Arabic too. ر or ڕ, ی or ي, ێ or ی: look twice. Not certain? `"sure": false`, and put the question in `ask`; the mapper sees it on the shop's card.
- `name` is the main name on the sign, the same text again in `name:ckb`, `name:ar` or `name:en`. The other two only if the sign shows them. Don't translate.
- `tag`: `shop=yes` only if neither the sign nor the window tells what is sold.
- `level`: street level is `"0"`. Empty means that nobody could tell. Look for it in the photos: found, then fill it in and take "Which floor?" out of `ask`; not found, then leave both as they are, and the mapper decides. Never put `"0"` as a guess. A sign between two floors belongs to the shop behind it; look for its entrance.
- One shop twice in the list? Keep one, and add the other's sign numbers to its `signs`.

## 3. Look for shops that were missed
About one shop in eight has no sign cut-out. Go through **every** sheet in `fronts/`, all three columns, also upper floors and corners. For each one you find, add an entry like the others: `id` goes on counting, `signs` is `[]`, `mapillary` is the number of the photo (in `fronts.json`: the sheet, the metres, first, second or third photo), `check_date` the day above that photo, `lat` and `lon` copied from its neighbour in the same building and moved by at least 0.00002.

Then `shops_report.md`, one line for every sheet:
```
left_01: nothing missed
left_02: added s198_L17 (barber above the hotel); a red sign at 45 m can't be read
Left out: #42 is an advert, #119 belongs to the next section
```

## 4. Still there?
If the newest photo of a spot shows another shop, the newer one goes in. If it shows an empty shop, leave it out and say so in the report.

## 5. Older points in OpenStreetMap
The check lists points close by. Only if it's plainly the same place, put its number in `existing_node`; the upload then updates it. Not sure? Leave `null` and ask in `ask`. Never remove anything.

## Check
`python3 section_shops.py check s198` has to end with "the list is complete". Every `LOOK` line needs a look, not always a change.

**Learned from section 291 (Gemini, 29 Dec 2026):** the missed-shop search, the phone numbers and the dates were right. Look twice at words such as ئاپارتمانی (apartments) and کۆمپانیای (company): the end looks the same on a blurred sign, and one is the motel's own board, the other a shop. A type is never guessed from such a word alone.
