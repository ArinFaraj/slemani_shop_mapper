// Another Mapillary photo for a shop or building that is in OSM already (Rawaz's rule, 30 Dec 2026: a mapper can always change the photo).
// Choosing a photo only notes it on this device; the button in the page's top bar sends all noted photos in one changeset. Only `mapillary`, and for shops a newer `check_date`, is changed.
// Used by section.html, shops.html, buildings.html and, through osmshop.js, road.html.
const PHOTO = (() => {
  const API = "https://api.openstreetmap.org/api/0.6/", KEY = "ssm_newphotos", TOKEN = "ssm_osm_token", MAX = 60;
  const esc = (v) => String(v).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const read = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } };
  const write = (q) => { try { localStorage.setItem(KEY, JSON.stringify(q)); return true; } catch (e) { say("This browser isn't saving your work, so the photo wasn't noted.", 7000); return false; } };
  const say = (m, ms = 5000) => toast(m, ms);
  let busy = false, btn = null, dlg = null;
  const id = (v) => { v = String(v).trim(); return (v.match(/(?:pKey|image_key)=(\d{10,})/) || v.match(/^(\d{10,})$/) || [])[1] || ""; };   // a link or a number
  const get = (ref) => (read(KEY, {})[ref] || {}).photo || "";
  function put(ref, o) {   // ref: node/1 or way/1. o: photo, was (OSM's photo), day (shops only, if known), label
    const q = read(KEY, {}); if (o.photo === o.was) delete q[ref]; else q[ref] = { photo: o.photo, day: o.day || "", label: o.label || ref };
    if (write(q)) say(o.photo === o.was ? "Back to the photo OSM has" : "Photo noted. The button at the top puts it into OSM."); bar();
  }
  function bar() {
    const n = Object.keys(read(KEY, {})).length, h = document.querySelector("header"); if (!h) return;
    if (!btn) { btn = document.createElement("button"); btn.id = "bPh"; btn.className = "b ok"; btn.onclick = ask; h.append(btn); dlg = document.createElement("dialog"); dlg.id = "phDlg"; document.body.append(dlg); }
    btn.hidden = !n; btn.style.display = n ? "" : "none"; btn.disabled = busy; btn.textContent = `Put ${n} new photo${n === 1 ? "" : "s"} into OSM`;
  }
  async function api(method, path, body) {
    const r = await fetch(API + path, { method, cache: "no-store", ...(method === "GET" ? {} : { body, headers: { Authorization: "Bearer " + read(TOKEN, ""), "Content-Type": "text/xml" } }) });
    if (!r.ok) { if (r.status === 401) { localStorage.removeItem(TOKEN); if (typeof showLogin === "function") showLogin(); } const e = new Error(r.status === 401 ? "your login has expired. Log in again" : `${r.status} ${(await r.text()).slice(0, 200)}`); e.status = r.status; throw e; }
    return r;
  }
  // what is noted, against OSM as it is now
  async function fresh() {
    const q = read(KEY, {}), refs = Object.keys(q).slice(0, MAX), todo = [], gone = [];
    for (const kind of ["node", "way"]) {
      const ids = refs.filter((r) => r.startsWith(kind + "/")).map((r) => r.split("/")[1]); if (!ids.length) continue;
      for (const e of (await (await api("GET", `${kind}s.json?${kind}s=${ids.join(",")}`)).json()).elements) {
        const ref = `${kind}/${e.id}`, w = q[ref]; if (!w) continue;
        if (e.visible === false) { gone.push(w.label); delete q[ref]; } else if ((e.tags || {}).mapillary === w.photo) delete q[ref]; else todo.push({ ref, kind, e, w });
      }
    }
    write(q); bar(); return { todo, gone };
  }
  const xml = (t) => Object.entries(t).map(([k, v]) => `<tag k="${esc(k)}" v="${esc(v)}"/>`).join("");
  function modify({ kind, e, w }, cs) {
    const t = { ...e.tags, mapillary: w.photo }; if (kind === "node" && t.check_date && w.day > t.check_date) t.check_date = w.day;
    const head = `id="${e.id}" version="${e.version}" changeset="${esc(cs)}"`;
    return kind === "node" ? `<node ${head} lat="${e.lat}" lon="${e.lon}">${xml(t)}</node>` : `<way ${head}>${e.nodes.map((n) => `<nd ref="${n}"/>`).join("")}${xml(t)}</way>`;
  }
  async function ask() {
    if (busy) return; if (!read(TOKEN, null)) return document.getElementById("login").click();
    busy = true; bar(); say("Reading OSM again…", 20000); let f;
    try { f = await fresh(); } catch (e) { return say("Couldn't read OSM, so nothing was changed: " + e.message, 8000); } finally { busy = false; bar(); }
    const lost = f.gone.length ? `Deleted in OSM since: ${f.gone.join(", ")}.` : ""; if (!f.todo.length) return say(lost || "OSM has these photos already", 6000);
    document.getElementById("toast").style.display = "none"; const n = f.todo.length, com = `Better street-level photo for ${n} ${f.todo.every((x) => x.kind === "way") ? "building" : f.todo.every((x) => x.kind === "node") ? "shop" : "shops and building"}${n === 1 ? "" : "s"} in Slemani`;
    dlg.innerHTML = `<h2>Put ${n} new photo${n === 1 ? "" : "s"} into OSM?</h2><p>Only the photo changes, and “last seen” where a shop's new photo is newer. ${esc(lost)}</p><ul style="list-style:none;padding:0">${f.todo.map((x) => `<li style="border-top:1px solid #363b46;padding:6px 0"><bdi>${esc(x.w.label)}</bdi><br><small style="overflow-wrap:anywhere">mapillary: ${esc((x.e.tags || {}).mapillary || "none")} → ${esc(x.w.photo)}</small></li>`).join("")}</ul><div class="row"><button class="b" data-x>Cancel</button><button class="b" data-f>Forget them</button><button class="b ok" data-ok>Upload to OSM</button></div>`;
    const on = (s, fn) => (dlg.querySelector(s).onclick = () => { dlg.close(); fn(); });
    on("[data-x]", () => {}); on("[data-f]", () => { const q = read(KEY, {}); f.todo.forEach((x) => delete q[x.ref]); write(q); bar(); tell({}); }); on("[data-ok]", () => send(com)); dlg.showModal(); dlg.scrollTop = 0;
  }
  const tell = (sent) => document.dispatchEvent(new CustomEvent("photos-in-osm", { detail: sent }));
  async function send(comment) {
    if (busy) return; busy = true; bar(); say("Uploading…", 30000); let cs = "", sending = false;
    try {
      const { todo } = await fresh(); if (!todo.length) return say("Nothing was uploaded: OSM changed just now.");
      cs = (await (await api("PUT", "changeset/create", `<osm><changeset>${xml({ created_by: "Slemani Shop Mapper", comment, source: "Mapillary", imagery_used: "Mapillary Images", hashtags: "#SlemaniShopMapper" })}</changeset></osm>`)).text()).trim();
      sending = true; await api("POST", `changeset/${cs}/upload`, `<osmChange version="0.6" generator="Slemani Shop Mapper"><modify>${todo.map((x) => modify(x, cs)).join("")}</modify></osmChange>`);
      const q = read(KEY, {}); todo.forEach((x) => { if (q[x.ref] && q[x.ref].photo === x.w.photo) delete q[x.ref]; }); write(q);
      say(`${todo.length} photo${todo.length === 1 ? "" : "s"} in OSM. Changeset ${cs}.`, 9000); tell(Object.fromEntries(todo.map((x) => [x.ref, x.w.photo])));
    } catch (e) { say(sending && !e.status ? `The connection dropped during changeset ${cs}. Tap the button again: it leaves out what is in OSM already.` : "Upload failed, nothing was changed: " + e.message, 12000); }
    finally { if (cs) api("PUT", `changeset/${cs}/close`, "").catch(() => {}); busy = false; bar(); }
  }
  addEventListener("DOMContentLoaded", bar); document.addEventListener("visibilitychange", () => document.hidden || bar());
  return { id, get, put };
})();
