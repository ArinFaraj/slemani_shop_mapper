# Help map a street

> **Not open yet.** Galawezh, the second road, is the trial. When it's done, this page will say how much of a Claude plan one road takes, and streets can be claimed.

You prepare one commercial street of Slemani with your own Claude account. Then it's checked and uploaded to OpenStreetMap, by you or by an experienced mapper.

## Two checks, two kinds of people
| Check | Needs | Doesn't need |
|---|---|---|
| **Names:** is each shop's name, type and floor what the sign and photo show? | reading Kurdish and Arabic, knowing the city | OpenStreetMap experience |
| **Buildings and upload:** do the outlines, streets and tags fit, and is nothing in OpenStreetMap twice? | experience as an OpenStreetMap mapper | reading Kurdish |

**You don't have to upload.** If you're new to OpenStreetMap, choose "Prepare": do steps 1 to 6, and an experienced mapper checks the buildings and uploads. The mapper who uploads is responsible for the edit, so they may change or leave out anything, and they name you in the changeset comment if you want that.

## Before you claim
Every shop street of Slemani is cut into numbered sections: both sides of the street, 500 m or less. Choose one on the **[claim map](https://rawazrauf.github.io/slemani_shop_mapper/claim.html)**.
- **Blue** sections are ready and **amber** ones are usable. Both are free to take.
- **Red** ones have to be [filmed](#how-to-film-a-street) before anyone can start.
- Claimed and finished sections have their own colours, with the name of the person.

**What you need:**

| | Prepare | Prepare and validate | Validate only |
|---|---|---|---|
| Read Kurdish and Arabic | yes | yes | no |
| GitHub account | yes | yes | yes |
| Claude plan that can run code and work with GitHub | yes | yes | no |
| Mapillary account, with your own free developer token | yes | yes | no |
| OpenStreetMap account, and buildings drawn before | no | yes | yes |

The button on the map opens a short form with the section filled in. It asks for your Mapillary name, and for your OpenStreetMap name if you also validate. **Start only after you get a yes there.** One section per person at a time. If nothing has happened for two weeks, the section is free again.

To validate only, tap a section marked "To validate" and say so in the comments of its claim.

## How to film a street
- **Ahead:** a dashcam, one pass in each direction, on two different days.
- **Sides:** a dashcam or phone at the side window, held sideways (landscape), pointing straight at the shops and high enough for the upper floors. Passes in both directions, on two different days, because parked cars change.
- Daylight, slowly, in the lane nearest the shops. Let someone else hold the camera or fix it firmly; the driver only drives. Wait for the GPS before you set off.
- Upload everything to Mapillary. The claim map is counted again from time to time, and then the section changes colour.
- 360 cameras are welcome as a trial. Nobody has tried one here yet.

## Steps
1. **Claim your section** on the [claim map](https://rawazrauf.github.io/slemani_shop_mapper/claim.html) and wait for the yes.
2. **Copy the repo.** Press Fork and **untick "Copy the main branch only"**, because the tools are on the `tools` branch. Open the Actions tab of your copy and allow workflows.
3. **Add your Mapillary token** to your copy: Settings, Secrets and variables, Actions, New repository secret, name `MLY_TOKEN`. Never put it in a file, an issue or a chat.
4. **Give it to your Claude:** "In my copy of slemani_shop_mapper, read `.claude/skills/map-a-road/SKILL.md` on the `tools` branch and prepare *(your street)*."
5. **Check the names.** Compare each one with its photo and tell your Claude what's wrong.
6. **Send two pull requests,** one to `main` (the road's pages) and one to `tools` (its data and lists). For `main`, change only `roads.js`, your folder `roads/<id>/` and new files in `photos/`. A check runs by itself.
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
