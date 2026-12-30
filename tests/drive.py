"""The step "drive" of a preparation job, with a pretended Mapillary: MLY_TOKEN=x python3 tests/drive.py s468
Nothing reaches Mapillary. It found on 30 Dec 2026 that a repair in front_photos.py had broken drive_photos.py, which runs a piece of it."""
import io, json, os, shutil, sys, tempfile, urllib.parse, urllib.request
from PIL import Image
os.environ.setdefault("MLY_TOKEN", "x"); sid = sys.argv[1] if len(sys.argv) > 1 else "s291"; sys.path.insert(0, os.getcwd())
from section_geo import Line, lonlat
G = Line(sid); PH = {}
for side, off, turn in (("left", -8, -90), ("right", 8, 90)):
    for s in range(0, int(G.L), 4):
        a, b = G.R.interpolate(s), G.R.interpolate(min(G.L, s + 3)); import math; br = math.degrees(math.atan2(b.x - a.x, b.y - a.y)) if s + 3 < G.L else br
        i = str(10 ** 6 + len(PH)); c = lonlat(a.x, a.y); PH[i] = dict(id=i, captured_at=1791000000000 + s, computed_compass_angle=(br + turn) % 360, compass_angle=br % 360, geometry={"type": "Point", "coordinates": c}, computed_geometry={"type": "Point", "coordinates": c}, camera_type="perspective", width=3840, height=2160, sequence="q", thumb_2048_url="https://pic/" + i)
def fake(r, timeout=0):
    u = r if isinstance(r, str) else r.full_url
    if u.startswith("https://pic/"): b = io.BytesIO(); Image.new("RGB", (8, 8)).save(b, "JPEG"); return io.BytesIO(b.getvalue())
    q = urllib.parse.urlparse(u); a = urllib.parse.parse_qs(q.query); last = q.path.rsplit("/", 1)[1]
    if last in PH: return io.BytesIO(json.dumps(PH[last]).encode())
    x0, y0, x1, y1 = map(float, a["bbox"][0].split(",")); return io.BytesIO(json.dumps({"data": [p for p in PH.values() if x0 <= p["geometry"]["coordinates"][0] <= x1 and y0 <= p["geometry"]["coordinates"][1] <= y1]}).encode())
urllib.request.urlopen = fake; had = os.path.exists("photos"); assert not had, "there is a folder photos/ here already"
sys.argv = ["front_photos.py", sid, "drive"]
try: exec(open("front_photos.py").read())
except SystemExit as e: assert not e.code, e
V = json.load(open("photos/views.json"))["photos"]; shutil.rmtree("photos"); n = {k: sum(v["side"] == k for v in V) for k in ("left", "right")}
print("RESULT:", "all good" if min(n.values()) > .8 * G.L / 4 else "FAILED", n)
