#!/bin/bash
# newclip.sh NN_TOPIC PREV_FOLDER   a new folder next to the previous clip with every script of the skill and the generic files of the previous clip (no scenes, no sounds)
set -e; H="$(cd "$(dirname "$0")" && pwd)"; mkdir "$1"; cd "$1"; mkdir -p vo subs audio frames test seg; cp "$H"/*.py "$H"/*.ttf "$H"/*.js "$H"/*.sh .; rm -f setup.sh newclip.sh sc_head.js; cp "$H/mk_script_rows.py" mk_script.py; for f in cam.js motion.js venv.path weather.json; do cp "../$2/$f" .; done; cp "$H/sc_head.js" sc_head.js; : > sc_x.js; echo ready
