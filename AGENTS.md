# Slemani Shop Mapper, tools branch: rules for any AI agent (Gemini, Claude or another)

This project maps the shops of Slemani (Sulaymaniyah) in OpenStreetMap from street photos. You prepare data. People check it and upload it.

1. Read the page of the road you were given in `roads/`, do only the task you were asked for, then stop.
2. The full method is in `.claude/skills/map-a-road/SKILL.md` and `playbook/`. It was written for Claude but holds for you too. Read only the page for your step.

## Never
- Never upload to OpenStreetMap or log in there.
- Never ask for a token or password, never write one into a file, and never print one.
- Never push to `main` or `tools`. Make your own branch and open a pull request into the branch you started from. If you can't open one, push the branch and say its name.
- Never change `.github/`, `*.html`, `*.js`, or files of another road. Only a page in `tasks/` can ask for a new file of that kind, and it names the file.
- Never invent anything. A name, letter or digit you can't read stays empty and is marked as not sure. A gap is fine, a wrong name is not.
- Never copy from Google Maps or any other map or website, and don't search the web for the shops. Use only the pictures in this repo. One exception: for `playbook/draw-buildings.md` you read the satellite picture in OpenStreetMap's own editor, through the links in `satellite.md`.

## Always
- Look at the pictures themselves. If you can't see pictures, say so at once and stop.
- Write names letter by letter as on the sign, in its own script. Don't translate, transliterate or tidy up.
- Run the check named in the task and put its last lines in the pull request.
- Say plainly what you didn't do or weren't sure about.

`bash setup.sh` installs what the scripts need and puts the site (`main`) next to this folder. Reading signs doesn't need it.
