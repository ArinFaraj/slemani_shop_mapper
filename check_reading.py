#!/usr/bin/env python3
"""Checks the file with the names read off the signs of a section. It can't see whether a name is right, only whether the file is complete and sensible.
  python3 check_reading.py s198        reads data/s198/signs.json and data/s198/read.json"""
import collections, json, re, sys
from section_geo import sec_id
d = "data/" + sec_id(sys.argv[1]); want = [f["no"] for f in json.load(open(d + "/signs.json"))["fronts"]]; R = json.load(open(d + "/read.json")); bad = []; look = []
KEYS = {"no", "shop", "name", "ku", "ar", "en", "tag", "floor", "phone", "sure", "same_as", "note"}; TAG = re.compile(r"(shop|amenity|office|craft|healthcare|leisure|tourism)=[a-z_]+")
AR, LA = re.compile(r"[\u0600-\u06FF]"), re.compile(r"[A-Za-z]"); KU = re.compile("[ێۆەڕڵڤگچپژک]"); no = [r.get("no") for r in R]; by = {r.get("no"): r for r in R}
bad += [f"{n}: missing" for n in want if n not in by] + [f"{n}: twice" for n, c in collections.Counter(no).items() if c > 1] + [f"{n}: no such cut-out" for n in no if n not in want]
for r in R:
    n = r.get("no"); b = lambda t: bad.append(f"{n}: {t}")
    if set(r) != KEYS: b(f"fields differ: {sorted(set(r) ^ KEYS)}"); continue
    if not isinstance(r["shop"], bool) or not isinstance(r["sure"], bool): b("shop and sure must be true or false")
    if any(not isinstance(r[k], str) for k in ("name", "ku", "ar", "en", "tag", "floor", "phone", "note")): b("texts must be text, empty if unknown"); continue
    if r["same_as"] is not None:
        o = by.get(r["same_as"])
        if not o or o["same_as"] is not None or r["same_as"] == n: b("same_as must name the one entry that holds the shop")
        continue
    if not r["shop"]: continue
    if r["sure"] and not r["name"]: b("sure, but no name")
    if r["name"] and r["name"] not in (r["ku"], r["ar"], r["en"]): b("name must be the same as ku, ar or en")
    if (r["ku"] and not AR.search(r["ku"])) or (r["ar"] and not AR.search(r["ar"])): b("ku and ar are for Kurdish and Arabic letters")
    if r["en"] and (AR.search(r["en"]) or not LA.search(r["en"])): b("en is for Latin letters")
    if r["ar"] and KU.search(r["ar"]): look.append(f"{n}: letters that Arabic doesn't have, is it Kurdish? {r['ar']}")
    if r["tag"] and not TAG.fullmatch(r["tag"]): b(f"tag looks wrong: {r['tag']}")
    if r["floor"] and not re.fullmatch(r"-?\d", r["floor"]): b("floor is a number, street level is 0")
    for p in filter(None, (q.strip() for q in r["phone"].split(";"))):
        if not re.fullmatch(r"0\d{3} \d{3} \d{4}|0\d{2} \d{3} \d{4}|\d{4}", p): look.append(f"{n}: unusual phone number {p}")
J = {f["no"]: f for f in json.load(open(d + "/signs.json"))["fronts"]}; new = max(f["date"] for f in J.values()); import datetime as dt
FR = json.load(open(d + "/fronts.json"))["rows"] if __import__("os").path.exists(d + "/fronts.json") else []
for r in R:                                                # shops change: a cut-out from an old photo has to be compared with the newest photos of that front
    f = J.get(r.get("no"))
    if not f or not r.get("shop") or r.get("same_as") is not None or (dt.date.fromisoformat(new) - dt.date.fromisoformat(f["date"])).days < 200: continue
    q = [w for w in FR if w["side"] == f["side"]]; w = min(q, key=lambda w: abs(w["at"] - f["along"])) if q else None
    if w and not re.search(r"(left|right)_\d\d", r["note"]): bad.append(f"{r['no']}: its cut-out is from {f['date']}. Is the shop still there? Look at fronts/{w['sheet']}.jpg around {w['at']:.0f} m, and write in note what you see there, with the name of the sheet")
S = [r for r in R if r.get("shop") and r.get("same_as") is None]; c = collections.Counter(r["name"] for r in S if r["name"]); look += [f"{k}: the same name in {v} entries, use same_as if it is one shop" for k, v in c.items() if v > 1]
print(f"{len(R)} of {len(want)} cut-outs, {len(S)} shops: {sum(r['sure'] for r in S)} sure, {sum(not r['sure'] for r in S)} not sure; {sum(r.get('same_as') is not None for r in R)} belong to another entry, {sum(not r.get('shop') for r in R)} are not shops")
print("\n".join(["LOOK  " + x for x in look[:30]] + ["WRONG " + x for x in bad[:40]]) or "Nothing odd."); print("RESULT:", "not finished" if bad else "the file is complete. Now a person has to compare every name with its sign."); sys.exit(bool(bad))
