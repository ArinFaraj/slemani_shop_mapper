# 4. Build, test, publish

- Build: `python3 build_strip.py <road>_<side> <strip>` then `PYTHONPATH=. python3 shops_into_buildings.py`. Road 39: `road39_north west3d`, `road39_south south3d`.
- In `walk/<road>_<side>.py`: `S` shops, `READ` names read off signs, `GONE`, `OUT`, `DONE` (shop to OSM point), `FIXES` (corrections he uploads himself; `"gone": 1` removes a point).
- Tests start their own server on port 8767 and never touch OSM. Working with Road 39 finished: `python3 tests/t300.py` (one shop, uploaded to a fake OSM), `t291.py` (north page), `t250.py` (buildings page). `t60`, `t240`, `t270` and `t290` hold the shared parts, but expect shops or corrections still waiting, so they stop on the finished road. Point them at the next road's data.
- Publish: commit on `main` and `tools`, `git pull --rebase`, `git push`, wait about 75 s for the Pages run.
- At most 60 things per upload; the page splits it.
- A shop with a similar name within 60 m is held back by the page.
