# Galawezh (Ring Road, option 2, 407 m)

The trial for "someone else's Claude does a road": use only this repo, write down whatever was missing, and note at the end what share of the weekly Claude limit it took.

- **Go:** waits for Rawaz.
- **Section 198** on the claim map (477 m, which includes the 407 m below), reserved for Rawaz.
- **Line:** `next_road/options.json`, the entry with `"len": 407`. Box with 150 m around it: `45.3939 35.5761 45.4006 35.5813`.
- **Coverage (26 Dec 2026): READY.** Both sides typically 5 days, front 24 days. Best drives: 28 Jul, 15 Oct and 31 Oct 2026.
- **Signs:** 396 Mapillary store-sign points within 45 m, for an estimated 50 shops.
- **OSM around it** (`data/around_galawezh.json`, fetch again on the day): 8 buildings within 45 m. Mastura Hotel (way 1544831395) just touches a street at its usual width; two unnamed ones (1165396032, 1236083539) by 1 to 2 m. 13 older points without `check_date`, mostly hotels, none inside a building. Keep clear of the grounds of مزگەوتی شێخ سەعیدی پیران, a park, a wall, SanMarket, and a power line with a tower.

## Next
1. Build the job "shop signs" (`playbook/3-signs.md`, part A) and try it on Road 39.
2. Add Galawezh to `roads.js`, fetch, draft the buildings.
