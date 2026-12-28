#!/usr/bin/env python3
"""Begins data/<id>/outline.json (playbook/draw-buildings.md) from buildings_read.json: which buildings form a row, and in words between which side streets.
  python3 outline_start.py s205        never overwrites a file that's there. null and [] are what has to be read off the satellite picture."""
import json, math, os, sys
from section_geo import Line, sec_id
sid = sec_id(sys.argv[1]); D = f"data/{sid}/"; G = Line(sid)
if os.path.exists(D + "outline.json"): sys.exit(D + "outline.json is there already")
L = json.load(open(D + "buildings_read.json")); F = json.load(open(D + "fronts.json")); P = json.load(open(D + "road.geojson"))["features"][0]["properties"]
C = ["north", "north-east", "east", "south-east", "south", "south-west", "west", "north-west"]; q = [G.R.interpolate(t, normalized=True) for t in (0, 1)]; b = math.degrees(math.atan2(q[1].x - q[0].x, q[1].y - q[0].y)); way = lambda d: C[round((d % 360) / 45) % 8]
blocks, between = [], []
for side in ("left", "right"):
    row = []; st = sorted((o for o in F["in_osm"] if o["what"] == "street" and o["side"] == side), key=lambda o: o["from_m"])
    def close():
        if not row: return
        ids = [x["order"] for x in row]; blocks.append(dict(side=side, buildings=ids, front=[], back=[], walls=[None] * (len(ids) + 1), note=""))
        m = (row[0]["from_m"] + row[-1]["to_m"]) / 2; name = lambda o: (f"side street {o['name']}" if o["name"].replace("-", "").isdigit() else o["name"]) if o["name"] else "an unnamed side street"
        a = [o for o in st if o["to_m"] <= m]; z = [o for o in st if o["from_m"] > m]
        between.append(dict(side=side, buildings=ids, text=f"between {name(a[-1])} and {name(z[0])}" if a and z else f"after {name(a[-1])}" if a else f"before {name(z[0])}" if z else "in this stretch"))
        row.clear()
    for x in [x for x in L if x["side"] == side]:
        if x["what"] == "gap" or x["osm_way"] is not None: close()      # a building that OSM has is not drawn again
        else: row.append(x)
    close()
json.dump(dict(read_by="", lean=None, lean_note="Metres east and north, per floor, from a roof down to its walls. Measure it: draw-buildings.md, last section", blocks=blocks, own=[], later=[], guess={"left": [], "right": []}, street=P.get("name:en") or P.get("name") or "", between=between, words={"left": way(b - 90) + " side", "right": way(b + 90) + " side", "from": way(b + 180)}, remarks={}, open=[]), open(D + "outline.json", "w"), ensure_ascii=False, indent=1)
print(f"{D}outline.json: {len(blocks)} rows, {sum(len(x['buildings']) for x in blocks)} buildings to read. A building that stands alone at an angle: move its number from blocks to own.")
