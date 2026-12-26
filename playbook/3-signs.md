# 3. Read the signs

1. List every place with a sign: Mapillary's store signs (`mly_signs.py`, `check_signs.py`, `check_signs_far.py`) plus the street picture. Run the check for both sides, every road. It found shops the picture missed on both sides of Road 39.
2. Cut the signs out at full size: write `data/crop_list.json` as `[[name, photo id, centre x, centre y, width, height], ...]`, commit, push, `bash fetch.sh "sign crops"`, `git fetch origin signs`. In a forward view the shop shows best 11 to 18 m before it.
3. Read them in sheets: `python3 crop_sheet.py out.jpg a.jpg b.jpg ...` (16 per picture). Fill `walk/<road>_<side>.py`.
4. Check each name against the sign again, letter by letter, then against the newest drive (gone, new, moved next door).
5. Look for an old OSM point under another spelling within 25 m and reuse it. Two real shops with nearly the same name: option `two=1`.
6. Words seen here: کوتاڵ fabric (`shop=fabric`), نوسینگەی خانووبەرە estate agent, نۆرینگە clinic. A delivery bag, bank logo or billboard isn't a shop. A sign on the roof can be the building's name.

## Planned: a sign reader outside the chat (not built yet)
A GitHub job sends each sign crop to a vision model through a paid API (Gemini, key as the GitHub secret `GEMINI_KEY`, never the free tier) and saves name, language, type, phone and "can't read" to a file. Claude then only looks at the doubtful ones.
**Test it on Road 39 first:** about 300 shops there have names Rawaz checked. Compare letter by letter, per language. Use it on a new road only if he is happy with the result.
