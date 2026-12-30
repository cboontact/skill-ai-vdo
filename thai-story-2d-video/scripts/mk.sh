#!/bin/bash
# mk.sh NAME scene:sec... -- NAME scene:sec...   rebuild scene.js once, then draw the check sheets two at a time
cd "$(dirname "$0")"; export PYTHONUTF8=1; PY="$(cat venv.path)"
[ ! -e sc_a.js ] || cat sc_a.js sc_b.js > sc.js
{ cat sc.js; echo '];'; if [ -e cam.js ]; then cat cam.js motion.js; else cat tail.js; fi; } > scenes.js; cat base.js lib.js lib[2-9]*.js scenes.js > scene.js; node --check scene.js || exit 1; "$PY" cues.py || exit 1
A=(); n=0; run(){ timeout 100 "$PY" tiktok_check.py "test/${A[0]}.png" "${A[@]:1}" 2>&1 | grep -A2 "Error:" | cut -c1-300 & n=$((n+1)); [ $((n%2)) = 0 ] && wait; A=(); }
for x in "$@"; do if [ "$x" = -- ]; then [ ${#A[@]} = 0 ] || run; else A+=("$x"); fi; done; run; wait
