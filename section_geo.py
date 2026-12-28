"""Metres of a section <-> longitude/latitude. s: metres along the section's line (as in buildings_read.json), c: metres away from that line. Both sides count c from 0 upwards; side is "left" or "right"."""
import json, math
try: from shapely.geometry import LineString, Point
except ImportError: LineString = Point = None
KX, KY = 111320 * math.cos(math.radians(35.57)), 110950
xy = lambda lon, lat: ((lon - 45.4) * KX, (lat - 35.57) * KY)
lonlat = lambda x, y: (round(x / KX + 45.4, 7), round(y / KY + 35.57, 7))
def sec_id(s): return "s" + str(s).strip().lstrip("sS").zfill(3)


class Line:
    def __init__(self, sid):
        sid = sec_id(sid); self.R = LineString([xy(*p) for p in json.load(open(f"data/{sid}/road.geojson"))["features"][0]["geometry"]["coordinates"]]); self.L = self.R.length
        # the line bends a little at every point: smooth its direction over 30 m, or neighbours on the inside of a bend would overlap

    def _at(self, s):
        q = self.R.interpolate(min(max(s, 0), self.L)); a, b = self.R.interpolate(max(0, min(s, self.L) - 15)), self.R.interpolate(min(self.L, max(s, 0) + 15)); d = math.hypot(b.x - a.x, b.y - a.y); u = ((b.x - a.x) / d, (b.y - a.y) / d)
        o = s - min(max(s, 0), self.L); return q.x + u[0] * o, q.y + u[1] * o, u

    def out(self, side, s, c):                             # -> metres east, north
        x, y, u = self._at(s); k = 1 if side == "left" else -1; return x - k * u[1] * c, y + k * u[0] * c

    def sc(self, p):                                       # metres east, north -> side, s, c
        s = self.R.project(Point(p))
        for _ in range(8): x, y, u = self._at(s); s += (p[0] - x) * u[0] + (p[1] - y) * u[1]
        x, y, u = self._at(s); k = u[0] * (p[1] - y) - u[1] * (p[0] - x); return ("left" if k > 0 else "right"), s, abs(k)
