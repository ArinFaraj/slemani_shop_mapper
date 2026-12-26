# One command after an upload (about 1 minute):  bash after_upload.sh        another road:  ROAD=<id> bash after_upload.sh
set -e; cd "$(dirname "$0")"; git pull -q --rebase; eval "$(python3 road.py)"
OLD=$(mktemp); if [ -f "$NOW" ]; then cp "$NOW" "$OLD"; else echo "[]" > "$OLD"; fi
if [ "$ID" = road39 ]; then bash fetch.sh "osm shops and streets"; else bash fetch.sh "osm shops and streets" "$BOX" "$ID"; fi
git pull -q --rebase; python3 after_upload.py "$OLD" "$NOW"
