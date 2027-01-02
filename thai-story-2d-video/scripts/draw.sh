#!/bin/bash
# draw.sh LIB.js   join the scenes; rename every name of LIB (this clip's own library) that an older library already uses (adds Q), then draw errors and one still per shot (test/p1.png, p3.png). Stops on a syntax error.
cd "$(dirname "$0")"; export PYTHONUTF8=1; P="$(cat venv.path)"; S=~/.claude/skills/thai-story-2d-video/scripts
for i in $(seq 40); do bash jn.sh > test/jn.txt 2>&1; n=$(grep -oP "Identifier '\K\w+(?=' has already)" test/jn.txt); [ -n "$n" ] || break; for f in "$1" sc_1.js sc_2.js sc_3.js sc_x.js cover.js; do [ -e "$f" ] && sed -i "s/\b$n\b/${n}Q/g" "$f"; done; echo "renamed $n -> ${n}Q"; done; cp "$1" "$S/"
grep -q Error test/jn.txt && { tail -8 test/jn.txt | cut -c1-300; exit 1; }
"$P" scan.py 6 2>&1 | tail -6 | cut -c1-300; "$P" shotq.py
