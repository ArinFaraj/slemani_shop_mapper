"""Pictures for the two corrections of fix_roads.py: the street mouth in the photos, OSM now, OSM after. Roads are drawn as wide as the 3D editor draws them. The plan is turned to look the way the photo looks."""
import cairocffi as C, cv2, json, math, numpy as np, sys
from shapely.geometry import LineString, box
from shapely.ops import unary_union
from fix_roads import *
F = {f["id"]: {int(i): p for i, p in f["nodes"].items()} for f in json.load(open("shop_mapper/fix.json"))}; COL = {"yellow": (.98, .93, .35), "orange": (.93, .66, .36), "red": (.78, .25, .22), "blue": (.35, .42, .9), "black": (.2, .2, .2), "grey": (.62, .62, .62), "beige": (.93, .9, .76), "white": (.97, .97, .97), "brown": (.6, .42, .3), "purple": (.5, .35, .65), "green": (.35, .6, .3)}
PW, PH, SC = 430, 330, 9.2                                     # one panel, pixels per metre
def strip(d, x, half=1250):
    G = json.load(open(f"shop_mapper/{d}data.json")); T = G["tile"]; x0, x1 = max(0, x - half), x + half; im = np.hstack([cv2.imread(f"shop_mapper/{d}strip/{t}.webp") for t in range(x0 // T, x1 // T + 1)]); o = x0 // T * T
    return cv2.resize(im[:, x0 - o:x1 - o], (PW, int(im.shape[0] * PW / (x1 - x0))), interpolation=cv2.INTER_AREA), x0, PW / (x1 - x0)
def edges(d, x):
    D = json.load(open(f"shop_mapper/{d}buildings.json")); X = [sorted(D["runs"][b["k"]]["x"][i] for i in b["w"]) for b in D["b"]]; return max((q[1] for q in X if q[1] <= x + 150), default=None), min((q[0] for q in X if q[0] >= x - 150), default=None)
def plan(way, south, m, c, ox, oy):
    w = W[way]; j = next(i for i in w["nodes"] if any(i in W[r]["nodes"] for r in (462555096, 1138708424))); X0, Y0 = xy(j); s = -1 if south else 1
    def P(p): dx, dy = p[0] - X0, p[1] - Y0; u, v = dx * EX + dy * EY, -dx * EY + dy * EX; return ox + PW / 2 + s * u * SC, oy + PH - 62 - s * v * SC
    c.save(); c.rectangle(ox, oy, PW, PH); c.clip(); c.set_source_rgb(.965, .957, .937); c.paint()
    R = [(LineString([P(xy(i, m)) for i in r["nodes"]]), width(r["tags"]) * SC, r) for r in ROAD]; view = box(ox - 60, oy - 60, ox + PW + 60, oy + PH + 60); area = unary_union([l.buffer(b / 2, cap_style=2) for l, b, r in R if l.intersects(view)])
    def shape(g, *rgb):
        for q in getattr(g, "geoms", [g]):
            if q.geom_type != "Polygon": continue
            for ring in [q.exterior, *q.interiors]: c.move_to(*ring.coords[0]); [c.line_to(*p) for p in ring.coords[1:]]; c.close_path()
            c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.set_source_rgb(*rgb); c.fill()
    shape(area, .80, .83, .86); bad = []
    for b in W.values():
        if not isb(b): continue
        q = Polygon([P(xy(i, m)) for i in b["nodes"]])
        if not q.intersects(view): continue
        shape(q, *COL.get(b["tags"].get("building:colour"), (.9, .9, .9))); c.move_to(*q.exterior.coords[0]); [c.line_to(*p) for p in q.exterior.coords[1:]]; c.close_path(); c.set_source_rgb(.25, .25, .25); c.set_line_width(1.3); c.stroke(); o = q.intersection(area)
        if o.area > 8: bad.append(o)
    for o in bad: shape(o, .88, .08, .08)
    l = next(l for l, b, r in R if r["id"] == way); c.set_source_rgb(1, .55, .1); c.set_line_width(2); c.move_to(*l.coords[0]); [c.line_to(*p) for p in l.coords[1:]]; c.stroke(); c.restore()
def text(c, t, x, y, size=17, rgb=(.1, .1, .1), bold=False, mid=False):
    c.select_font_face("DejaVu Sans", C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL); c.set_font_size(size); e = c.text_extents(t); c.move_to(x - e[2] / 2 if mid else x, y); c.set_source_rgb(*rgb); c.show_text(t)
def picture(cols, m, out, arrows=True):
    HP = 142; H = 40 + HP + 2 * (PH + 34) + 6; S = C.ImageSurface(C.FORMAT_RGB24, len(cols) * (PW + 8) + 8, H); c = C.Context(S); c.set_source_rgb(1, 1, 1); c.paint()
    for k, (way, name, d, x, cut) in enumerate(cols):
        ox = 8 + k * (PW + 8); text(c, name + (" (south side)" if d else " (north side)"), ox + 4, 27, 19, bold=True); im, x0, f = strip(d, x); im = im[:HP] if im.shape[0] > HP else im; bgra = np.dstack([im, np.full(im.shape[:2], 255, "u1")]).copy(); t = C.ImageSurface.create_for_data(bytearray(bgra.tobytes()), C.FORMAT_RGB24, im.shape[1], im.shape[0], im.shape[1] * 4); c.set_source_surface(t, ox, 38); c.paint()
        a, b = edges(d, x)
        if arrows and cut:
            xa, xb = ox + (a - x0) * f, ox + (b - x0) * f; c.set_source_rgb(.1, .65, 1); c.set_line_width(2.5)
            for q in (xa, xb): c.move_to(q, 38); c.line_to(q, 38 + im.shape[0]); c.stroke()
            c.set_source_rgba(1, 1, 1, .88); c.rectangle((xa + xb) / 2 - 33, 48, 66, 25); c.fill(); text(c, f"{(b - a) / 70:.0f} m", (xa + xb) / 2, 67, 18, bold=True, mid=True)
        for r, (lab, mm) in enumerate((("OSM now", {}), ("After this change", m))):
            oy = 40 + HP + r * (PH + 34); text(c, lab, ox + 4, oy + 24, 16, (.3, .3, .3)); plan(way, bool(d), mm, c, ox, oy + 32)
    S.write_to_png(f"/home/claude/out/{out}.png"); cv2.imwrite(f"shop_mapper/south/{out.replace('-', '_')}.webp", cv2.imread(f"/home/claude/out/{out}.png"), [cv2.IMWRITE_WEBP_QUALITY, 82])
picture([(334607806, "113-14", "", 70289, 1), (334607788, "113-12", "", 73682, 1), (224090869, "113-8", "", 84908, 1), (320507627, "111-36", "south/", 53253, 1)], F["side-blocks"], "fix-blocks")
picture([(224096014, "117-16", "", 21115, 0), (224100134, "113-22", "", 51828, 0), (224100146, "111-46", "south/", 68723, 0), (462554522, "111-48", "south/", 72023, 0), (224090876, "113-2", "", 99444, 0)], F["side-streets"], "fix-streets")
