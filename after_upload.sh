# One command after an upload: bash after_upload.sh   (about 1 minute)
set -e; cd "$(dirname "$0")"; git pull -q --rebase; cp data/osm_now.json /tmp/osm_before.json
bash fetch.sh "osm shops and streets"; git pull -q --rebase; python3 after_upload.py /tmp/osm_before.json
