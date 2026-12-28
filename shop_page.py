#!/usr/bin/env python3
"""python3 shop_page.py s198: turns data/s198/shops_checked.json into what shops.html reads:
sections/s198/shops.json and one cut-out per Mapillary sign in sections/s198/signs/."""
import json, os, re, sys
from PIL import Image

sid = sys.argv[1]
D, out = f"data/{sid}", f"shop_mapper/sections/{sid}"
shops = json.load(open(f"{D}/shops_checked.json", encoding="utf-8"))
signs = {f["no"]: f for f in json.load(open(f"{D}/signs.json", encoding="utf-8"))["fronts"]}
os.makedirs(f"{out}/signs", exist_ok=True)
W, H, PER = 640, 560, 12          # the sheets of shop_signs.py: 4 x 3 cells, 6 px apart

def nums(note):
    found = []
    for part in re.findall(r"[Ss]igns? #[#\d,–\- and/]+", note):
        for a, b in re.findall(r"(\d+)(?:\s*[–-]\s*#(\d+))?", part):
            found += range(int(a), int(b or a) + 1)
    return [n for n in dict.fromkeys(found) if n in signs]

# what is still open for Rawaz to decide (START-HERE.md, 28 Dec)
ASK = {"s198_R01": "Check one letter: شاڕێی or شارێی?", "s198_L17": "Check one letter: رێبین or ڕێبین?",
       "s198_L15": "Are دبي كافي and Dubai Café one business?"}
for s in shops:
    s["signs"] = nums(s.get("note", ""))
    for n in s["signs"]:
        p = f"{out}/signs/{n}.webp"
        if not os.path.exists(p):
            sh = Image.open(f"{D}/signs/sheet_{signs[n]['sheet']:02d}.jpg")
            j = (n - 1) % PER
            x, y = (j % 4) * (W + 6), (j // 4) * (H + 6)
            sh.crop((x, y + 26, x + W, y + H)).save(p, quality=72)
    why = []
    if s["id"] in ASK: why.append(ASK[s["id"]])
    if s["tag"] == "shop=yes": why.append("The kind of shop isn't known. Choose it if you know it.")
    if not s["sure"]: why.append("Marked as not certain. Compare with the photo.")
    if not s["name"]: why.append("No name on the sign; it goes up without one.")
    s["why"] = " ".join(why)
    s["note"] = s.get("note", "").replace("Claude: ", "")
json.dump(shops, open(f"{out}/shops.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(shops), "shops,", sum(bool(s["signs"]) for s in shops), "with cut-outs,", len(os.listdir(f"{out}/signs")), "cut-outs,", sum(bool(s["why"]) for s in shops), "to look at")
