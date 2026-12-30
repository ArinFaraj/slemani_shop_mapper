# 3. Read the signs: Mapillary first, gaps second

Mapillary has already found the shop signs. Start the shop list from its signs, not from our own street picture (Rawaz, 26 Dec 2026). On Road 39 it was done the other way round, and signs were cut out by hand.

This can run while the mapper checks the buildings. They see the shops only when the buildings are in OSM.

## A. Take the signs out of Mapillary
API: `https://graph.mapillary.com`, with `MLY_TOKEN`, so it runs as a GitHub job.

| Call | Gives |
|---|---|
| `map_features?object_values=object--sign--store&bbox=w,s,e,n&fields=id,geometry,aligned_direction,first_seen_at,last_seen_at,images&limit=2000` | every sign as a point on the map, its dates, and the photos it was seen in. Use small boxes along the road |
| `<photo id>/detections?fields=id,value,geometry` | the outline of each sign in that photo (`object--sign--store`). The geometry is packed; `check_signs.py` unpacks it |
| `<sign id>/detections?fields=id,geometry,image` | the same outlines straight from the sign, in every photo. Works, and saves a step |
| `<photo id>?fields=thumb_original_url,captured_at` | the full-size photo to cut from, and its date |

1. Get all sign points on both sides of the section.
2. For each sign choose the newest photo where the outline is large and not cut off at the edge. iPhone photos are fine for reading; the position comes from the sign's map point.
3. Cut it out with some room around it, so the whole front can be judged too.
4. Put signs of the same front together: one shop often has several (Road 39: 1,301 points for about 305 shops).
5. Order them along each side, by block, and save sheets of 16 plus a list: sign id, side, block, photo, date, first and last seen.

**The job:** `bash fetch.sh "shop signs" "" "198"`, with the section number from the claim map, does 1 to 5 in about 3 minutes. It writes `data/s198/signs.json` and sheets of 12 cut-outs in `data/s198/signs/`. First run, 26 Dec 2026, section 198: 562 signs, 124 cut-outs, most of them easy to read. One shop can still show up in several cut-outs, also from across the road. Without computer: GitHub, Actions, "Fetch data", Run workflow, task "shop signs", the number in the last box.

**Several views of each sign** (30 Dec 2026): the job also saves up to 6 cut-outs of every sign, from other angles and days: `data/s198/sign_views.json` and `sign_views/<number>_<photo>.webp`. A section that has its numbers already gets only these with `bash fetch.sh "shop signs" "" "198 views"`. **Never run it without `views` once the signs are read: that numbers them anew, and `read.json` refers to the numbers.** `shop_page.py` puts up to 6 per shop on the Shops page; the mapper taps the photo that becomes the `mapillary` tag. Mapillary sometimes ties a neighbour's sign to the wrong one, so look through them before publishing; wrong ones go into `data/<id>/views_out.json`, then run `shop_page.py` again. Test: `tests/sign_views.py`.

## B. Read them
1. Read the sheets into `data/s<number>/read.json` (format and rules: `playbook/read-signs.md`; any AI can do it, see `AGENTS.md`) and run `python3 check_reading.py s<number>`. Then fill `walk/<road>_<side>.py`. Mapillary gives no text, no shop type and no floor.
2. Check each name against the sign again, letter by letter.
3. Look for an old OSM point under another spelling within 25 m and reuse it. Two real shops with nearly the same name: option `two=1`.
4. کوتاڵ is a fabric shop (`shop=fabric`), even with dresses in the window. A delivery bag, bank logo or billboard isn't a shop. A sign on the roof can be the building's name.

## C. Only now look for gaps
Mapillary had a sign for about 87% of Road 39's shops, so expect roughly one in eight to be missing.
1. Go along the street picture or the drive, block by block, and add what has no sign yet: small or Kurdish-only signs, kiosks, corners, upper floors, signs behind poles.
2. Signs left over from A that match no shop: look at each one (`check_signs.py`, `check_signs_far.py`).
3. Past the end of the road's OSM line there may be more shops.

## D. Still there?
Check every shop in the newest drive: gone, new, or moved next door. `last_seen_at` only says when a photo last saw the spot, not that the shop is open. In a forward view the shop shows best 11 to 18 m before it.

## Planned: a sign reader outside the chat (not built yet)
A second GitHub job sends the cut-outs from A to a vision model through a paid API (Gemini, key as the GitHub secret `GEMINI_KEY`, never the free tier) and saves name, language, type, phone and "can't read" to a file. Claude then only looks at the doubtful ones.
**Test it on Road 39 first:** about 300 shops there have names Rawaz checked. Compare letter by letter, per language. Use it on a new road only if he is happy with the result.
