"""Move the shops still waiting for upload just inside the building they belong to (2 m behind its front). Run after build_strip.py and buildings.py."""
import road
import json, os, buildings as B
SH = json.load(open(road.data("road_shift.json"))) if os.path.exists(road.data("road_shift.json")) else {}   # buildings that a waiting correction moves along the road (fix_roads.py): their shops go where they are inside before and after it
for p, q in ((road.SITE + "buildings.json", road.SITE + "data.json"), (road.SITE + "south/buildings.json", road.SITE + "south/data.json")):
    D = json.load(open(p)); G = json.load(open(q)); n = 0; put = {}
    for s in sorted(G["shops"], key=lambda s: float(s.get("level") or 0)):
        if s.get("done"): continue
        for b in D["b"]:
            R = D["runs"][b["k"]]; (u0, u1), (x0, x1) = [R["w"][i] for i in b["w"]], [R["x"][i] for i in b["w"]]
            if min(x0, x1) <= s["x"] < max(x0, x1):
                u = u0 + (s["x"] - x0) / (x1 - x0) * (u1 - u0); sh = SH.get("south", {}).get(b["n"], 0) if D["side"] < 0 else 0; u = min(max(u + sh, u0 + .7 + max(sh, 0)), u1 - .7 + min(sh, 0)); o = B.np.array([R["o"][1] * B.KX, R["o"][0] * B.KY]); e = B.np.array(R["e"]); nv = B.np.array([-e[1], e[0]]) * D["side"]; c = B.np.array([s["ll"][1] * B.KX, s["ll"][0] * B.KY]) - o
                if s.get("node") and u0 < c @ e < u1 and b["v"] < c @ nv < b["v"] + b["d"]: break   # its point in OSM stands in the right building already
                v = b["v"] + 2
                while any(abs(u - a) < 1.2 and abs(v - w) < 1.2 for a, w in put.setdefault(b["id"], [])): v += 1.4   # shops above one another: the higher ones a little further in
                put[b["id"]].append((u, v)); pt = o + e * u + nv * v; s["ll"] = [round(float(pt[1]) / B.KY, 7), round(float(pt[0]) / B.KX, 7)]; n += 1; break
    json.dump(G, open(q, "w"), ensure_ascii=False, separators=(",", ":")); print(q, "moved", n, "of", len(G["shops"]))
