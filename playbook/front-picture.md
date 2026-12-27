# The picture of the whole street front, both sides

One long picture per side, to scale, 30 pixels per metre, lined up with the map. The mapper scrolls along it on `section.html` while checking the buildings, with a box around each front. First made for section 198 on 27 Dec 2026. **No AI makes it: scripts do. An AI or a person only starts them, looks at the result and sets a few pins.**

**Needs first:** `data/s198/outlines.geojson` (`draw-buildings.md`), because the picture is projected onto the front lines of the outlines.

## 1. The photos (GitHub job, 5 minutes)
`bash fetch.sh "front photos" "" "198 drive 2026-10-15"`, or on github.com: Actions, Fetch data, task "front photos", last box `198 drive 2026-10-15`.
- Name the day yourself: the newest day on which both sides were driven in the lane **far** from the buildings. From the near lane tall buildings are cut off. Without a day the script takes the one that shows most of the section, and on section 198 that was too near.
- The photos go to the branch `photos`, which holds one section at a time.
- Only this step needs the Mapillary token, so only the owner of the repo can start it.

## 2. The picture (one command, about an hour)
- GitHub job: task "front photos", last box `198 picture`. Saves to `data/s198/front/` on `tools`. The script runs there without any AI and without a computer of your own.
- Or anywhere with Python and git: `python3 front_picture.py s198`.

It works out where each camera stood (COLMAP with LightGlue), then projects the photos onto the fronts (`front_strip.py`). For every half metre it takes the photo with the fewest trees, poles and cars in front.

## 3. Look and line up (you: an AI that can see pictures, or a person)
Open `data/s198/front_left_check.jpg` and `front_right_check.jpg`. The yellow boxes are the outlines, the small numbers metres. The right side runs from high metres to low, as you see it from the road. Every front should fill its box.
- **Something shows twice or is missing** where two drives meet: move one piece in `data/s198/pins.json`, `"move": {"l2/1": -11}` (metres; the names of the pieces are printed).
- **A stretch is shifted:** pin a wall that's certain on the satellite picture, `"left": [[131.6, 131.8]]` = metres in the picture, metres on the map. Few pins, 30 m or more apart.
- **One wall is off and its neighbours fit:** the outline may be wrong. Don't pin it. Look at the satellite picture again and correct `outline.json`. On section 198 this moved two walls, by 4.4 m and 1.8 m.
- Then `python3 front_picture.py s198 strip`, which skips the hour of solving if `/tmp/f_s198` is still there. A new solve can cut the pieces differently, so look at the pins again after one.

## 4. On the site
Copy `data/s198/front/*` to `sections/s198/` on `main`, in a pull request. The page finds the picture by itself and works without one too.

## What to expect
- Trees and poles that no photo looks past stay in the picture. Tall buildings can be cut off at the top. Buildings that stand at an angle to the road look shifted by a metre or two.
- A wall you didn't pin that still fits is a real confirmation, because the picture and the outline come from different sources.
- Don't count floors here if the top is cut off; use `data/s198/fronts/`.
