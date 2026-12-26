"""A metre grid to lay over the satellite picture in iD: python3 grid.py s198 -> data/s198/grid.geojson, and the links to open. Push it first: iD reads it from GitHub.
Lines across the road every 10 m of the section (s), lines along it every 10 m away from its line (c). The labels say side, s and c."""
import json, math, subprocess, sys
from section_geo import Line, lonlat
sid = sys.argv[1]; G = Line(sid); f = []; end = math.ceil(G.L / 10) * 10
def line(pts, name): f.append({"type": "Feature", "properties": {"name": name} if name else {}, "geometry": {"type": "LineString", "coordinates": [lonlat(*p) for p in pts]}})
def dot(p, name): f.append({"type": "Feature", "properties": {"name": name}, "geometry": {"type": "Point", "coordinates": lonlat(*p)}})
for side in ("left", "right"):
    for s in range(0, end + 1, 10):
        line([G.out(side, s, 10), G.out(side, s, 70)], "")
        for c in (20, 40, 60): dot(G.out(side, s, c), f"{side[0].upper()}{s}/{c}") if s % 20 == 0 else None
    for c in range(10, 71, 10): line([G.out(side, s, c) for s in range(0, end + 1, 5)], "")
json.dump({"type": "FeatureCollection", "features": f}, open(f"data/{sid}/grid.geojson", "w"))
repo = "/".join(subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip().removesuffix(".git").split("/")[-2:])
raw = f"https://raw.githubusercontent.com/{repo}/tools/data/{sid}/grid.geojson"
for side in ("left", "right"):
    for s in range(30, end, 60):
        lo, la = lonlat(*G.out(side, s, 40)); print(f"{side} {s - 30} to {s + 30} m: https://ideditor-release.netlify.app/#background=Mapbox&map=20/{la:.5f}/{lo:.5f}&disable_features=points,traffic_roads,service_roads,paths,buildings,building_parts,indoor,landuse,boundaries,water,rail,pistes,aerialways,power,past_future,others&gpx={raw}")
