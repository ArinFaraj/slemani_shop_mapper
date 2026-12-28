#!/usr/bin/env python3
"""First files of a section, from the claim map: python3 start_section.py 205 -> data/s205/road.geojson. Prints the box for fetch_osm.py (150 m to spare), nothing else on stdout."""
import json, math, os, re, subprocess, sys
from section_geo import sec_id
sid = sec_id(sys.argv[1]); assert re.fullmatch(r"s\d{3}", sid), "a section has three digits"
subprocess.run("git fetch -q --depth 1 origin main", shell=True, check=True)
S = json.loads(subprocess.run("git show FETCH_HEAD:sections.json", shell=True, capture_output=True, check=True).stdout)["sections"]
sec = next((s for s in S if s["id"] == sid[1:]), None) or sys.exit(f"{sid} isn't on the claim map")
os.makedirs(f"data/{sid}", exist_ok=True)
json.dump({"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"name": sec["n"], "name:en": sec["en"]}, "geometry": {"type": "LineString", "coordinates": [[x, y] for y, x in sec["g"]]}}]}, open(f"data/{sid}/road.geojson", "w"), ensure_ascii=False)
la, lo = [p[0] for p in sec["g"]], [p[1] for p in sec["g"]]; dy = 150 / 110950; dx = 150 / (111320 * math.cos(math.radians(35.57)))
print(f"{min(lo) - dx:.4f} {min(la) - dy:.4f} {max(lo) + dx:.4f} {max(la) + dy:.4f}")
