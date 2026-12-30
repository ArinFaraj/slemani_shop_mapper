#!/usr/bin/env python3
"""python3 shop_page.py s198: turns data/s198/shops_checked.json into what shops.html reads:
sections/s198/shops.json, one cut-out per Mapillary sign in sections/s198/signs/, and up to 6 views of each shop's sign in
sections/s198/sign_views/ (from the job "shop signs" with "198 views"); the mapper taps the one that becomes the mapillary tag."""
import glob, json, os, re, shutil, sys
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

OUT = json.load(open(f"{D}/views_out.json")) if os.path.exists(f"{D}/views_out.json") else {}      # {shop id: ["<number>_<photo>", or "<number>" for all of that cut-out]}: views that show a neighbour's sign, taken out by hand
VIEWS = json.load(open(f"{D}/sign_views.json")) if os.path.exists(f"{D}/sign_views.json") else {}
os.makedirs(f"{out}/sign_views", exist_ok=True); [os.remove(f) for f in glob.glob(f"{out}/sign_views/*.webp")]

def views(s, most=6):
    """The views of all cut-outs that were read as this shop: the linked photo first, then large ones, other days before more of the same day."""
    C = {}
    for n in s["signs"]:
        for v in VIEWS.get(str(n), []):
            if {str(n), f"{n}_{v['photo']}"} & set(OUT.get(s["id"], [])): continue
            if (v["main"] or v["photo"] == s["mapillary"]) and (v["photo"] not in C or C[v["photo"]]["score"] < v["score"]): C[v["photo"]] = {**v, "n": n}
    V = [C.pop(s["mapillary"])] if s["mapillary"] in C else []
    while C and len(V) < most:
        best = max(C.values(), key=lambda v: v["score"] * .7 ** sum(u["day"] == v["day"] for u in V)); V.append(C.pop(best["photo"]))
    for v in V: shutil.copy(f"{D}/sign_views/{v['n']}_{v['photo']}.webp", f"{out}/sign_views/")
    return [{"p": v["photo"], "day": v["day"], "n": v["n"]} for v in V]

for s in shops:
    s["signs"] = [n for n in s["signs"] if n in signs] if "signs" in s else nums(s.get("note", ""))
    for n in s["signs"]:
        p = f"{out}/signs/{n}.webp"
        if not os.path.exists(p):
            sh = Image.open(f"{D}/signs/sheet_{signs[n]['sheet']:02d}.jpg")
            j = (n - 1) % PER
            x, y = (j % 4) * (W + 6), (j // 4) * (H + 6)
            sh.crop((x, y + 26, x + W, y + H)).save(p, quality=72)
    s["views"] = views(s)
    if os.path.exists(own := f"{D}/signs/{s['id']}.jpg"):          # a better picture of this shop's sign
        Image.open(own).save(f"{out}/signs/{s['id']}.webp", quality=80); s["signs"].insert(0, s["id"])
    why = []
    if s.get("ask"): why.append(s["ask"])          # a question for the mapper, from shops_checked.json
    if s["tag"] == "shop=yes": why.append("The kind of shop isn't known. Choose it if you know it.")
    if not s["sure"]: why.append("Marked as not certain. Compare with the photo.")
    if not s["name"]: why.append("No name on the sign; it goes up without one.")
    s["why"] = " ".join(why); s.pop("ask", None)
    s["note"] = s.get("note", "").replace("Claude: ", "")
json.dump(shops, open(f"{out}/shops.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
if os.path.exists(f"{D}/views.json"): shutil.copy(f"{D}/views.json", out)          # every photo along the section, for "Other photos": fetch.sh "look up photos" "<box>" "s198"
else: print(f"no {D}/views.json: the page can't offer other photos. Run the job 'look up photos' with {sid} as the ids")
print(len(shops), "shops,", sum(bool(s["signs"]) for s in shops), "with cut-outs,", len(os.listdir(f"{out}/signs")), "cut-outs,", sum(bool(s["why"]) for s in shops), "to look at,", sum(len(s["views"]) > 1 for s in shops), "with several views")
