"""A metre grid to lay over the satellite picture in iD: python3 grid.py s198 -> data/s198/grid.geojson, and data/s198/satellite.md with the links to open. Push both first: iD reads the grid from GitHub.
Lines across the road every 10 m of the section (s), lines along it every 10 m away from its line (c). The labels say side, s and c."""
import json, math, subprocess, sys
from section_geo import Line, lonlat, sec_id
sid = sec_id(sys.argv[1]); G = Line(sid); f = []; end = math.ceil(G.L / 10) * 10
def line(pts, name): f.append({"type": "Feature", "properties": {"name": name} if name else {}, "geometry": {"type": "LineString", "coordinates": [lonlat(*p) for p in pts]}})
def dot(p, name): f.append({"type": "Feature", "properties": {"name": name}, "geometry": {"type": "Point", "coordinates": lonlat(*p)}})
for side in ("left", "right"):
    for s in range(-30, end + 31, 10):
        line([G.out(side, s, 10), G.out(side, s, 70)], "")
        for c in (20, 40, 60): dot(G.out(side, s, c), f"{side[0].upper()}{s}/{c}") if s % 20 == 0 else None
    for c in range(10, 71, 10): line([G.out(side, s, c) for s in range(-30, end + 31, 5)], "")
json.dump({"type": "FeatureCollection", "features": f}, open(f"data/{sid}/grid.geojson", "w"))
repo = "/".join(subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip().removesuffix(".git").split("/")[-2:])
url = lambda side, s, name: (lambda p: f"https://ideditor-release.netlify.app/#background=Mapbox&map=20.5/{p[1]:.5f}/{p[0]:.5f}&disable_features=points,traffic_roads,service_roads,paths,buildings,building_parts,indoor,landuse,boundaries,water,rail,pistes,aerialways,power,past_future,others&gpx=https://raw.githubusercontent.com/{repo}/tools/data/{sid}/{name}")(lonlat(*G.out(side, s, 42)))
t = f"# Satellite picture of {sid}, 60 m at a time\n\nOpen a link, close the welcome window, read. Don't draw or save anything in the editor.\n\n| Side | Metres | To read | To compare, once drawn |\n|---|---|---|---|\n"
for side in ("left", "right"):
    for s in range(30, end, 60): t += f"| {side} | {s - 30} to {s + 30} | [grid]({url(side, s, 'grid.geojson')}) | [outlines]({url(side, s, 'outlines_roofs.geojson')}) |\n"
out = f"data/{sid}/satellite{'' if repo == 'rawazrauf/slemani_shop_mapper' else '_own'}.md"          # in somebody's copy the links go to that copy, in a file that isn't handed in
open(out, "w").write(t); print(out)
