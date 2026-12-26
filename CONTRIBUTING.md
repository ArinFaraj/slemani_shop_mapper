# Help map a street

> **Not open yet.** Galawezh, the second road, is the trial. When it's done, this page will say how much of a Claude plan one road takes, and streets can be claimed.

You prepare one commercial street of Slemani with your own Claude account. Then it's checked and uploaded to OpenStreetMap, by you or by an experienced mapper.

## Two checks, two kinds of people
| Check | Needs | Doesn't need |
|---|---|---|
| **Names:** is each shop's name, type and floor what the sign and photo show? | reading Kurdish and Arabic, knowing the city | OpenStreetMap experience |
| **Buildings and upload:** do the outlines, streets and tags fit, and is nothing in OpenStreetMap twice? | experience as an OpenStreetMap mapper | reading Kurdish |

**You don't have to upload.** If you're new to OpenStreetMap, choose "Prepare only" in the claim form: do steps 1 to 5, check the names, and an experienced mapper checks the buildings and uploads. The mapper who uploads is responsible for the edit, so they may change or leave out anything, and they name you in the changeset comment if you want that.

## What you need
- For the names: you read Kurdish and Arabic. Every shop name has to be compared with its sign by a person.
- Only if you upload yourself: an OpenStreetMap account, and some experience with drawing buildings. This is the part Claude is weakest at.
- A Claude plan that can run code and work with your GitHub account.
- A free Mapillary developer token of your own.

## Steps
1. **Choose a street.** Take a blue one from the [map](docs/eligibility-map.png), 500 m or less, and claim it with the issue form "Claim a road". Wait for a yes, so nobody does it twice.
2. **Copy the repo.** Press Fork and **untick "Copy the main branch only"**, because the tools are on the `tools` branch. Open the Actions tab of your copy and allow workflows.
3. **Add your Mapillary token** to your copy: Settings, Secrets and variables, Actions, New repository secret, name `MLY_TOKEN`. Never put it in a file, an issue or a chat.
4. **Give it to your Claude:** "In my copy of slemani_shop_mapper, read `.claude/skills/map-a-road/SKILL.md` on the `tools` branch and prepare *(your street)*."
5. **Send two pull requests,** one to `main` (the road's pages) and one to `tools` (its data and lists). For `main`, change only `roads.js`, your folder `roads/<id>/` and new files in `photos/`. A check runs by itself.
6. **Check the names.** Compare each one with its photo and tell your Claude what's wrong, so the corrections are in your pull request.
7. **Upload, or hand over.** Once your street is on the [site](https://rawazrauf.github.io/slemani_shop_mapper/), log in with your own OSM account. Buildings first, then shops, in small uploads. Compare each name with the sign before you tick it.

Logging in to OSM works only on that site, not on your copy.

## Rules
- **Never copy anything from Google Maps or another map,** not even a name or a phone number. Use only the street photos, the signs you've seen yourself and what OpenStreetMap already has.
- By sending a road you agree that it may go into OpenStreetMap under its licence (ODbL).
- What you upload is your edit. Don't tick what you haven't looked at.
- Never invent a name or a phone number. If the sign can't be read, leave it empty.
- Tags follow the OSM wiki. The full list is in the playbook.
- Answer comments on your changesets.

Your code is shared under the MIT licence of this repo. Street photos stay CC BY-SA (Mapillary), map data ODbL (OpenStreetMap contributors).
