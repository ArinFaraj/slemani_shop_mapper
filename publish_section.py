#!/usr/bin/env python3
"""Puts a prepared section on the site, for whoever looks after the repo: python3 publish_section.py s205, after its pull request into tools was merged. Then commit on main."""
import glob, os, shutil, subprocess, sys
from section_geo import sec_id
sid = sec_id(sys.argv[1]); D, S = f"data/{sid}", "shop_mapper/sections"; os.makedirs(f"{S}/{sid}", exist_ok=True)
shutil.copy(f"{D}/outlines.geojson", f"{S}/{sid}.geojson"); [shutil.copy(f, f"{S}/{sid}/") for f in glob.glob(f"{D}/front/*")]
if os.path.exists(f"{D}/shops_checked.json"): subprocess.run([sys.executable, "shop_page.py", sid], check=True)
print(f"section.html?s={sid} and shops.html?s={sid}: commit sections/ on main. For the buildings page the claim gets the label prepared.")
