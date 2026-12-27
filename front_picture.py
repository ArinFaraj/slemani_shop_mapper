#!/usr/bin/env python3
"""The picture of all building fronts of a section, both sides, start to finish. No AI needed.
On GitHub: job "Fetch data", task "front photos", first with "198 drive 2026-10-15" (fetches that day's side-facing photos to the branch "photos"), then with "198 picture" (this script, about an hour).
On a computer: python3 front_picture.py s198 [photos folder]      needs git, and installs what's missing with pip
Writes data/s198/front/. Look at the check picture afterwards and line it up with data/s198/pins.json (front_strip.py says how), then run again with "strip" to skip the solving."""
import collections, glob, json, os, subprocess, sys
sid = "s" + sys.argv[1].lstrip("sS").zfill(3); again = "strip" in sys.argv[2:]; rest = [a for a in sys.argv[2:] if a not in ("picture", "strip")]; PH = rest[0] if rest else "/tmp/photos"; W = f"/tmp/f_{sid}"; sh = lambda c: subprocess.run(c, shell=True, check=True); os.makedirs(W, exist_ok=True); pip = f"{sys.executable} -m pip install -q "
try: import cv2, lightglue, maxflow, pycolmap, rapidocr_onnxruntime, scipy, shapely, torch
except ImportError:
    x = "" if subprocess.run(pip + "torch --index-url https://download.pytorch.org/whl/cpu", shell=True).returncode == 0 else "torch "
    sh(pip + x + "pycolmap rapidocr-onnxruntime PyMaxflow scipy shapely pillow opencv-python-headless git+https://github.com/cvg/LightGlue")
if not os.path.exists(PH + "/views.json"): sh(f'git clone -q --depth 1 -b photos "$(git remote get-url origin)" {PH}')
V = json.load(open(PH + "/views.json")); assert V["section"].lstrip("sS").zfill(3) == sid[1:], f"the branch photos holds section {V['section']}: fetch the photos of {sid} first"
D = collections.defaultdict(list); [D[v["side"], v["sequence"]].append(v["s"]) for v in V["photos"]]; run = []; env = dict(os.environ, OMP_NUM_THREADS="1")
for side in ("left", "right"):
    for n, (_, q) in enumerate(sorted((min(s), q) for (sd, q), s in D.items() if sd == side and len(s) > 9), 1): run.append((side, f"{W}/{side[0]}{n}", q))
print("drives:", [(a, os.path.basename(b), len(D[a, q])) for a, b, q in run], flush=True)
if not again:
    P = []; todo = list(run)
    while todo or P:                                       # as many at a time as there are processors
        while todo and len(P) < (os.cpu_count() or 2): _, w, q = todo.pop(0); P.append((w, subprocess.Popen([sys.executable, "reconstruct.py", "dash:" + q[:3], w, "9999", PH], env=env, stdout=open(w + ".log", "w"), stderr=subprocess.STDOUT)))
        w, p = P.pop(0); p.wait(); print(os.path.basename(w), "solved" if p.returncode == 0 else "FAILED", open(w + ".log").read()[-400:].strip().replace("\n", " | "), flush=True)
for side in ("left", "right"):
    w = [b for a, b, _ in run if a == side and glob.glob(b + "/out3/*")]
    if w: sh(" ".join([sys.executable, "front_strip.py", sid, side, PH, *w]))
