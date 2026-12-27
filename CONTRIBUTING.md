# Help map Slemani

Every shop street goes through three pairs of hands. Choose the part that suits you. You can do more than one.

| | 1. Preparer | 2. Mapper | 3. Street checker |
|---|---|---|---|
| **What you do** | Get a section ready with an AI assistant: building outlines, and shop names read from street photos | Decide what is right, correct it, and put the buildings and shops into OpenStreetMap | Walk the street and photograph each shop with Fotoshi, to see if the map is true |
| **Suits you if** | you're good with AI tools and GitHub | you're an experienced OpenStreetMap mapper and know the city | you have a phone and 20 minutes |
| **You need** | an AI assistant that can run code and look at pictures (Claude, Gemini or another), GitHub, Mapillary | an OpenStreetMap account; reading Kurdish and Arabic | the free app [Fotoshi](https://wiki.openstreetmap.org/wiki/Fotoshi) |
| **You don't need** | OpenStreetMap experience | AI, GitHub or going out | any mapping experience |
| **Can I start?** | Not yet. Galawezh, the second road, is the trial | Yes, for a trial block: [write to Rawaz](https://www.openstreetmap.org/user/Rawaz) | Yes, on [Jamal Erfan Street (39)](https://www.openstreetmap.org/#map=18/35.56990/45.39675) |

**The mapper decides.** What a preparer sends is a suggestion, and AI makes mistakes. Nothing goes into OpenStreetMap until a mapper has looked at it, and the upload is the mapper's own edit.

## Rules for everyone
- **Never copy anything from Google Maps or another map,** not even a name or a phone number. Use only the street photos, signs you've seen yourself, and what OpenStreetMap already has.
- Never invent a name or a phone number. If a sign can't be read, leave it empty.
- What you send may go into OpenStreetMap under its licence (ODbL).

## 1. Preparers
Every shop street is cut into numbered sections: both sides of the street, 500 m or less.

1. **Claim a section** on the [claim map](https://rawazrauf.github.io/slemani_shop_mapper/claim.html). Blue ones are ready and amber ones usable; red ones have to be [filmed](#how-to-film-a-street) first. The button opens a short form. **Start only after you get a yes there.** One section per person at a time. If nothing has happened for two weeks, it's free again.
2. **Copy the repo.** Press Fork and **untick "Copy the main branch only"**, because the tools are on the `tools` branch. Open the Actions tab of your copy and allow workflows.
3. **Add your own free Mapillary token** to your copy: Settings, Secrets and variables, Actions, New repository secret, name `MLY_TOKEN`. Never put it in a file, an issue or a chat.
4. **Give it to your AI:** "In my copy of slemani_shop_mapper, read `AGENTS.md` on the `tools` branch and prepare section *(number)*."
5. **Look at the result yourself.** Compare the outlines and names with the photos, and have mistakes corrected. Mark what you're not sure about, so the mapper looks there first.
6. **Send two pull requests,** one to `main` (the road's pages) and one to `tools` (its data and lists). For `main`, change only `roads.js`, your folder `roads/<id>/` and new files in `photos/`. A check runs by itself.

## 2. Mappers
You get a section where the outlines, names, types and floors are already filled in, next to the photos and the satellite picture.

1. **Take a section** marked "To map" on the claim map and say so in its comments, or [write to Rawaz on OpenStreetMap](https://www.openstreetmap.org/user/Rawaz). He makes sure nobody else is on it.
2. **Buildings first.** Compare each outline with the satellite picture and the street photo. Correct corners, floors and names, or leave a building out.
3. **Then the shops.** Compare each name, type and floor with the sign. Add shops that are missing.
4. **Upload in small pieces,** logged in with your own OpenStreetMap account on this site. The page reads OpenStreetMap again first and holds back what already seems to be mapped.
5. **Look after it.** Answer comments on your changesets. When street checkers have been there, correct what their photos show; [osm.fotoshi.com](https://osm.fotoshi.com) shows the photos inside an OpenStreetMap editor.

Don't tick what you haven't looked at. Keep names in other languages (`name:ar`, `name:en`) when you change a place. Tags follow the OSM wiki; the full list is in the playbook on the `tools` branch.

## 3. Street checkers
A photo taken on the spot is the best proof that a shop is there. If somebody has already done the same shop, a second photo helps too.

1. Get Fotoshi for [iPhone](https://apps.apple.com/app/id6800547303) or [Android](https://play.google.com/store/apps/details?id=com.fotoshi.app).
2. On a street that's mapped already, take one clear photo of a shopfront with its sign, and link it to that shop on the map.
3. Go on to the next one. Start anywhere and do as many as you like.
4. **Closed, renamed or not on the map?** Photograph the front, then tell whoever invited you, or leave a note at that spot on [openstreetmap.org](https://www.openstreetmap.org).

Your photos are public and carry your user name. Fotoshi blurs faces by itself, but keep number plates out of the picture. If a shop owner doesn't want a photo, skip that shop. Go in daylight and watch the traffic.

## How to film a street
Streets that are red on the claim map need new photos first. Anyone can film.
- **Ahead:** a dashcam, one pass in each direction, on two different days.
- **Sides:** a dashcam or phone at the side window, held sideways (landscape), pointing straight at the shops and high enough for the upper floors. Passes in both directions, on two different days, because parked cars change.
- Daylight, slowly, in the lane nearest the shops. Let someone else hold the camera or fix it firmly; the driver only drives. Wait for the GPS before you set off.
- Upload everything to Mapillary. The claim map is counted again from time to time, and then the section changes colour.
- 360 cameras are welcome as a trial. Nobody has tried one here yet.

---
Your code is shared under the MIT licence of this repo. Street photos stay CC BY-SA (Mapillary), Fotoshi photos CC BY, map data ODbL (OpenStreetMap contributors).
