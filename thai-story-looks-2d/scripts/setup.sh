#!/bin/bash
# setup.sh WORKDIR [A|B|C] [PREVIOUS_WORKDIR]   the pipeline of thai-story-2d-video with the lit drawing kit instead of the cartoon libraries
set -e; H="$(cd "$(dirname "$0")" && pwd)"; O="$H/../../thai-story-2d-video/scripts/setup.sh"; W="$1"; L="${2:-A}"; [ -e "$O" ] || { echo "needs the skill thai-story-2d-video next to this one"; exit 1; }
case "$L" in A) n=0;; B) n=1;; C) n=2;; *) echo "look must be A, B or C"; exit 1;; esac
new=1; [ ! -e "$W/scenes.js" ] || new=0; if [ -n "$3" ]; then bash "$O" "$W" "$3"; else bash "$O" "$W"; fi; cd "$W"; rm -f lib*.js cam.js motion.js tail.js mk.sh camorder.js sc.js; cp "$H"/cine*.js "$H/cst.py" .
[ $new = 0 ] || cp "$H/../example/scenes_magneto.js" scenes.js; echo $n > look
sed -i.bak 's/^js() {.*/js() { { cat base.js cine*.js; echo "LOOK=$(cat look);"; cat scenes.js; } > scene.js; }/' build.sh; rm -f build.sh.bak
echo "look $L. Write scenes.js, then: python cst.py NAME scenes.js [A|B|C] scene:second ...  -> test/NAME.png"
