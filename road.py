"""Which road the tools work on. ROAD=<id> python3 <script>; without it, Road 39. The list is roads.js on the site (main), so page and tools can't disagree.
Files of a road: its data in data/<id>/, its lists in walk/<id>_*.py, its pages in shop_mapper/roads/<id>/. Road 39 came first and keeps its old places."""
import json, os
ID = os.environ.get("ROAD", "road39"); _s = open("shop_mapper/roads.js", encoding="utf8").read(); ROADS = json.loads(_s[_s.index("const ROADS = [") + 14:_s.index("\n];") + 2])
C = next((r for r in ROADS if r["id"] == ID), None)
if not C: raise SystemExit(f"{ID} is not in shop_mapper/roads.js. There: " + ", ".join(r["id"] for r in ROADS))
SITE = "shop_mapper/" + C["dir"]; FIRST = ID == "road39"
_old = {"road.geojson": "pilot_road_39.geojson", "images.geojson": "pilot_images.geojson", "images_iphone.geojson": "pilot_images_iphone.geojson", "roof_fit.json": "road39_roof_fit.json"}
def data(n): return "data/" + (_old.get(n, n) if FIRST else f"{ID}/{n}")
if __name__ == "__main__": print(f"NOW='{data('osm_now.json')}' BOX='{C['box']}' ID='{ID}'")      # for after_upload.sh
