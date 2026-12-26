#!/usr/bin/env bash
# Everything the scripts need, on a fresh machine. The site (branch main) is put next to this folder and linked as shop_mapper.
cd "$(dirname "$0")" || exit 1
python3 -m pip install -q numpy scipy shapely pillow opencv-python-headless mapbox-vector-tile pyyaml 2>/dev/null || python3 -m pip install -q --break-system-packages numpy scipy shapely pillow opencv-python-headless mapbox-vector-tile pyyaml || echo "Some packages are missing; reading signs works without them."
if [ ! -e shop_mapper ]; then git fetch -q --depth 1 origin main:refs/remotes/origin/main && git worktree add -q -B site "../$(basename "$PWD")_site" origin/main && ln -s "../$(basename "$PWD")_site" shop_mapper || echo "The site could not be added; reading signs works without it."; fi
python3 road.py 2>/dev/null; echo "Ready."
