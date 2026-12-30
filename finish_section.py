#!/usr/bin/env python3
"""Make a finished section small on the site: python3 finish_section.py s198 <OSM user name> <address of its GitHub release>
Only when everything is in OSM, its release is published and downloaded again to compare, and Rawaz has said yes.
Takes the sign cut-outs away (signs/, sign_views/); the shops page then shows the whole Mapillary photo. The stitched street pictures (left_*.webp, right_*.webp) ALWAYS stay (Rawaz, 30 Dec 2026).
Everything stays on this branch in data/<id>/. Then commit sections/ on main."""
import glob, json, os, shutil, sys
sid, by, release = sys.argv[1:4]; S = "shop_mapper/sections"; D = f"{S}/{sid}"
if not release.startswith("https://github.com/rawazrauf/slemani_shop_mapper/releases/tag/"): sys.exit("That isn't a release of this repo")
street = sorted(glob.glob(f"{D}/left_*.webp") + glob.glob(f"{D}/right_*.webp"))
for f in (f"{D}/signs", f"{D}/sign_views"): shutil.rmtree(f, ignore_errors=True)
L = json.load(open(f"{D}/shops.json"))
for s in L: s["signs"], s["views"] = [], []
json.dump(L, open(f"{D}/shops.json", "w"), ensure_ascii=False, separators=(",", ":"))
for p in (f"{S}/{sid}.geojson", f"data/{sid}/outlines.geojson"):
    g = json.load(open(p)); f = g.pop("features"); g.update(by=by, release=release, features=f); json.dump(g, open(p, "w"), ensure_ascii=False)
assert street == sorted(glob.glob(f"{D}/left_*.webp") + glob.glob(f"{D}/right_*.webp")) and street
print(sid, "now", round(sum(os.path.getsize(os.path.join(r, x)) for r, _, q in os.walk(D) for x in q) / 1e6, 1), "MB on the site,", len(street), "street pictures kept")
