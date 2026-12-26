// The roads on this site. Both pages and the tools read this list (road.py). To add a road, add an entry and put its files in its folder.
// sides: first the side the street picture shows left to right along the road's line, then the other one (its files go in "south/" whatever its real direction).
const ROADS = [
  {
    "id": "road39",
    "name": "39 Jamal Erfan",
    "dir": "",
    "street": "Jamal Erfan street",
    "on": "Jamal Erfan street (39)",
    "sides": ["North side", "South side"],
    "words": ["north", "south"],
    "from": ["west", "east"],
    "span": [185, 1645],
    "length": 1640,
    "box": "45.3915 35.5650 45.4085 35.5720",
    "address": {"addr:street": "شەقامی جەمال عیرفان ٣٩", "addr:street:en": "39 Jamal Erfan Street", "addr:city": "سلێمانی", "addr:postcode": "46001"}
  }
];
// Which one: ?road=<id>, else the one used last, else the first.
const ROAD = (() => { let last = ""; try { last = JSON.parse(localStorage.getItem("ssm_road")) || ""; } catch (e) {} const q = new URLSearchParams(location.search).get("road"), by = (i) => ROADS.find((r) => r.id === i), r = by(q) || by(last) || ROADS[0]; if (by(q)) try { localStorage.setItem("ssm_road", JSON.stringify(q)); } catch (e) {} return r; })();
// The road menu shows as soon as there are two roads. busy() says whether an upload is running.
function roadMenu(before, busy) {
  if (ROADS.length < 2) return;
  const s = document.createElement("select"); s.id = "roadSel"; s.setAttribute("aria-label", "Road"); for (const r of ROADS) s.add(new Option(r.name, r.id, false, r === ROAD)); before.before(s);
  s.onchange = () => { if (busy()) { s.value = ROAD.id; return; } try { localStorage.setItem("ssm_road", JSON.stringify(s.value)); } catch (e) {} location.href = location.pathname + "?road=" + s.value; };
}
