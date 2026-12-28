"""Standalone test for .github/check_road.py on main: python3 tests/check_road.py"""
import json, os, shutil, subprocess, sys, tempfile

SCRIPT = os.path.abspath("shop_mapper/.github/check_road.py")
WEBP = b"RIFF\x1a\x00\x00\x00WEBPVP8 \x0e\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
GOOD_GEO = {"type": "FeatureCollection", "street": "Galawezh", "lean": {"Mapbox": [0.42, 0.0]}, "features": [
    {"type": "Feature", "properties": {"id": "L1", "note": "Building 1"}, "geometry": {"type": "Polygon", "coordinates": [[[45.397, 35.579], [45.398, 35.579], [45.398, 35.580], [45.397, 35.579]]]}}
]}
GOOD_SIDE = {"w": 100, "h": 100, "tile": 100, "px": 30, "flip": False, "line": [[45.397, 35.579], [45.398, 35.580]]}

bad = []
def ok(name, cond, note=""):
    print(("OK  " if cond else "FAIL"), name, note)
    if not cond: bad.append(name)

def run_case(changes, base_files=None):
    d = tempfile.mkdtemp(prefix="chkroad_")
    try:
        git = lambda *a: subprocess.run(["git", "-C", d, *a], capture_output=True, text=True, check=True)
        git("init", "-q", "-b", "main")
        git("config", "user.name", "t"); git("config", "user.email", "t@t")
        for p, data in (base_files or {"sections/s198.geojson": json.dumps(GOOD_GEO), "sections.json": "{}"}).items():
            fp = os.path.join(d, p); os.makedirs(os.path.dirname(fp), exist_ok=True)
            open(fp, "wb").write(data.encode() if isinstance(data, str) else data)
        git("add", "."); git("commit", "-qm", "base"); git("checkout", "-qb", "pr")
        for p, data in changes.items():
            fp = os.path.join(d, p)
            if data is None: os.remove(fp)
            else:
                os.makedirs(os.path.dirname(fp), exist_ok=True)
                open(fp, "wb").write(data.encode() if isinstance(data, str) else data)
        git("add", "-A"); git("commit", "-qm", "pr")
        r = subprocess.run([sys.executable, SCRIPT, "main", "pr"], cwd=d, capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr
    finally:
        shutil.rmtree(d, ignore_errors=True)

rc, out = run_case({
    "sections/s199.geojson": json.dumps(GOOD_GEO),
    "sections/s199/left.json": json.dumps(GOOD_SIDE),
    "sections/s199/left_0.webp": WEBP,
    "sections/s199/right_12.webp": WEBP,
})
ok("allows valid new section files", rc == 0, out.strip().splitlines()[-1])

rc, out = run_case({"sections/s198.geojson": json.dumps(GOOD_GEO) + " "})
ok("refuses editing an existing section file", rc != 0 and "existing sections" in out, out.strip().splitlines()[-1])

rc, out = run_case({"sections/s198.geojson": None})
ok("refuses deleting an existing section file", rc != 0 and "existing sections" in out, out.strip().splitlines()[-1])

rc, out = run_case({"sections.json": '{"sections":[]}'})
ok("sections.json stays forbidden", rc != 0, out.strip().splitlines()[-1])

for p in ("sections/s19.geojson", "sections/s1999.geojson", "sections/s199/foo.json", "sections/s199/left_100.webp", "sections/s199/left_0.jpg"):
    rc, out = run_case({p: "{}"})
    ok(f"refuses bad path {p}", rc != 0, out.strip().splitlines()[-1])

rc, out = run_case({"sections/s199/left_0.webp": b"not a webp"})
ok("refuses fake webp in sections/", rc != 0 and "not a real webp" in out, out.strip().splitlines()[-1])

rc, out = run_case({"sections/s199.geojson": "{broken"})
ok("refuses broken geojson", rc != 0 and "broken JSON" in out, out.strip().splitlines()[-1])

html_geo = json.loads(json.dumps(GOOD_GEO)); html_geo["features"][0]["properties"]["note"] = "<script>alert(1)</script>"
rc, out = run_case({"sections/s199.geojson": json.dumps(html_geo)})
ok("refuses HTML in geojson", rc != 0 and "HTML" in out, out.strip().splitlines()[-1])

far_geo = json.loads(json.dumps(GOOD_GEO)); far_geo["features"][0]["geometry"]["coordinates"] = [[[44.0, 35.579], [44.001, 35.579], [44.001, 35.580], [44.0, 35.579]]]
rc, out = run_case({"sections/s199.geojson": json.dumps(far_geo)})
ok("refuses geojson outside Slemani", rc != 0 and "outside Slemani" in out, out.strip().splitlines()[-1])

far_side = dict(GOOD_SIDE, line=[[45.397, 36.0], [45.398, 35.580]])
rc, out = run_case({"sections/s199/left.json": json.dumps(far_side)})
ok("refuses side json outside Slemani", rc != 0 and "outside Slemani" in out, out.strip().splitlines()[-1])

print("RESULT:", f"{len(bad)} failed: {bad}" if bad else "all good")
sys.exit(bool(bad))
