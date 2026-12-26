"""data/eligibility.json -> shop_mapper/docs/eligibility-map.png (drawn in Chromium, which shapes the text properly)."""
import collections, datetime as dt, json, math, sys
from playwright.sync_api import sync_playwright
D = json.load(open("data/eligibility.json")); P = D["pieces"]; K, M = 111.32 * math.cos(math.radians(35.56)), 110.95
X0, X1, Y0, Y1 = 45.326, 45.482, 35.519, 35.6085; W = 2400; S = W / ((X1 - X0) * K); H = round((Y1 - Y0) * M * S); TOP, BOT = 420, 150
xy = lambda q: ((q[0] - X0) * K * S, (Y1 - q[1]) * M * S); path = lambda g: "M" + "L".join("%.1f %.1f" % xy(q) for q in g)
C = {"ready": "#1f6fd6", "usable": "#eda100", "not enough": "#d03b3b"}; INK, MUTED, BG = "#17222c", "#55616b", "#f6f4ef"
shop = lambda p: p["signs"] * 100 >= 3 * p["m"]
km = collections.Counter(); [km.update({p["e"]: p["m"] / 1000}) for p in P if shop(p)]
base = "".join(f'<path d="{"".join(path(p["g"]) for p in P if p["h"] in hs)}" stroke="{c}" stroke-width="{w}"/>' for hs, w, c in ((("residential", "unclassified", "living_street"), 1.5, "#d9d5cb"), (("tertiary",), 3, "#cbc6ba"), (("secondary", "primary"), 5, "#c2bcae"), (("trunk",), 7, "#bcb5a6")))
lines = "".join(f'<path d="{"".join(path(p["g"]) for p in P if p["e"] == e and shop(p) == big)}" stroke="{C[e]}" stroke-width="{w}" opacity="{o}"/>' for big, w, o in ((False, 3.4, .75), (True, 11, 1)) for e in ("not enough", "usable", "ready"))
def txt(x, y, s, size=50, w=600, fill=INK, a="start", halo=True): return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}"' + (f' stroke="{BG}" stroke-width="12" stroke-linejoin="round" paint-order="stroke"' if halo else "") + f'>{s}</text>'
LAB = json.load(open("data/eligibility_labels.json")); lab = ""      # [text, lon, lat, dx, dy, anchor, strong]
for s, lo, la, dx, dy, a, strong in LAB:
    x, y = xy((lo, la)); lab += (f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x + dx:.0f}" y2="{y + dy:.0f}" stroke="{INK}" stroke-width="4"/><circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{INK}" stroke="#fff" stroke-width="4"/>' if strong else "") + txt(x + dx + (14 if a == "start" and strong else -14 if a == "end" and strong else 0), y + dy + 15, s, 46 if strong else 38, 750 if strong else 550, INK if strong else MUTED, a)
leg = "".join(f'<path d="M{x} 226h90" stroke="{C[e]}" stroke-width="22" stroke-linecap="round"/>' + txt(x + 124, 243, t, 50, 750, halo=False) + txt(x + 124, 298, u, 38, 450, MUTED, halo=False) + txt(x + 124, 346, f"{km[e]:.0f} km of shop streets", 38, 450, MUTED, halo=False) for x, e, t, u in ((60, "ready", "Ready", "Both sides and front, 2+ days"), (840, "usable", "Usable", "Both sides and front, at least 1 day"), (1560, "not enough", "Not enough", "Gaps: film them first")))
d = lambda s: "{0.day} {0:%b %Y}".format(dt.date.fromisoformat(s))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H + TOP + BOT}" font-family="Inter,'Noto Sans Arabic','DejaVu Sans',sans-serif"><rect width="100%" height="100%" fill="{BG}"/>
<svg y="{TOP}" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><g fill="none" stroke-linecap="round" stroke-linejoin="round">{base}{lines}</g>{lab}
<g transform="translate({W - 80} 90)"><path d="M0-56L22 16 0 3-22 16Z" fill="{INK}"/><text y="58" text-anchor="middle" font-size="36" font-weight="800" fill="{INK}">N</text></g>
<g transform="translate({W - 60 - S:.0f} {H - 34})"><path d="M0-10V6H{S:.0f}V-10" fill="none" stroke="{INK}" stroke-width="5"/>{txt(S / 2, -20, "1 km", 38, 700, a="middle")}</g></svg>
{txt(60, 108, "Which Slemani streets are filmed well enough to map?", 74, 800, halo=False)}{leg}
<rect y="{TOP + H}" width="{W}" height="{BOT}" fill="{INK}"/>{txt(60, TOP + H + 62, f"Thick lines: shop streets (3 or more Mapillary shop signs per 100 m). Thin: few shops. Grey: hardly filmed, or a middle lane.", 36, 500, "#fff", halo=False)}{txt(60, TOP + H + 114, f"Photos up to {d(D['photos_until'])}. Doesn’t see roadworks, glare or blocked views. Roads © OpenStreetMap contributors. Photos and signs: Mapillary.", 32, 400, "#c6d0d8", halo=False)}</svg>'''
open("/tmp/e.html", "w").write('<!DOCTYPE html><meta charset="utf-8"><body style="margin:0">' + svg)
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": W, "height": H + TOP + BOT}); g.goto("file:///tmp/e.html"); g.screenshot(path=sys.argv[1] if len(sys.argv) > 1 else "shop_mapper/docs/eligibility-map.png"); b.close()
print(W, H + TOP + BOT, {k: round(v) for k, v in km.items()})
