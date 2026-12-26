"""Checks a pull request that brings a road. It only reads the files; nothing from the pull request is ever run.   python3 .github/check_road.py <base> <head>
Why so strict: the pages hold people's OSM logins, so a road may bring data and pictures but no code."""
import json, re, subprocess, sys
base, head = sys.argv[1:3]; git = lambda *a: subprocess.run(["git", *a], capture_output=True, check=True).stdout; bad = []; note = []
start = git("merge-base", base, head).decode().strip(); show = lambda c, p: git("show", f"{c}:{p}")
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for k, v in x.items(): yield k; yield from strings(v)
    elif isinstance(x, list):
        for v in x: yield from strings(v)
def split(t): i = t.index("const ROADS = [") + 14; j = t.index("\n];") + 2; return t[:i] + t[j:], json.loads(t[i:j])
size = 0
for l in git("diff", "--name-status", "--no-renames", start, head).decode().splitlines():
    st, p = l.split("\t", 1)
    if p == "roads.js":
        try:
            (c0, r0), (c1, r1) = split(show(start, p).decode()), split(show(head, p).decode())
            if c0 != c1: bad.append("roads.js: only the list may change, not the code around it")
            if r1[:len(r0)] != r0: bad.append("roads.js: an existing road was changed; only add yours at the end")
            for r in r1[len(r0):]:
                if r.get("dir") != f"roads/{r.get('id')}/" or not re.fullmatch(r"[a-z0-9_]+", r.get("id", "")): bad.append(f"roads.js: \"dir\" must be roads/<id>/ for {r.get('id')}")
                if any("<" in s or "${" in s for s in strings(r)): bad.append("roads.js: no < or ${ in the texts")
        except Exception as e: bad.append(f"roads.js can't be read: {e}")
        continue
    ok = re.fullmatch(r"roads/[a-z0-9_]+/(south/)?(data|buildings|fix|play/play)\.json|roads/[a-z0-9_]+/(south/)?strip/\d+\.webp|roads/[a-z0-9_]+/(south/)?play/[\w-]+\.bin|roads/[a-z0-9_]+/(south/)?[\w-]+\.webp|photos/\d+\.webp", p)
    if not ok: bad.append(f"{p}: not a road's data or picture, so this needs a person to read every line"); continue
    if p.startswith("photos/") and st != "A": bad.append(f"{p}: existing photos can't be changed or removed"); continue
    if st == "D": continue
    b = show(head, p); size += len(b)
    if p.endswith(".webp") and not (b[:4] == b"RIFF" and b[8:12] == b"WEBP"): bad.append(f"{p}: not a real webp picture")
    if p.endswith(".json"):
        try: d = json.loads(b)
        except ValueError as e: bad.append(f"{p}: broken JSON ({e})"); continue
        x = [s for s in strings(d) if re.search(r"<\s*[a-zA-Z/!]|javascript:", s)]
        if x: bad.append(f"{p}: HTML in a text: {x[0][:60]!r}")
        if p.endswith("/data.json"):
            S = d.get("shops", []); far = [s.get("id") for s in S if not (35.45 < s["ll"][0] < 35.70 and 45.20 < s["ll"][1] < 45.60)]; note.append(f"{p}: {len(S)} shops, {sum(not (s.get('name') or s.get('kn')) for s in S)} without a name, {sum(not s.get('tags') for s in S)} without a type")
            if far: bad.append(f"{p}: outside Slemani: {far[:5]}")
if size > 200e6: bad.append(f"{size / 1e6:.0f} MB is too much for one road")
print(f"{size / 1e6:.1f} MB of road files"); print("\n".join(note)); print("\n".join("PROBLEM  " + x for x in bad[:40]) or "All fine. A person still has to look at the road itself."); sys.exit(bool(bad))
