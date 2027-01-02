#!/bin/bash
# save_example.sh NAME: copy this clip's own files into the skill's example folder as *_NAME.*
D=~/.claude/skills/thai-story-2d-video/example-incursion
for f in sc_x.js sc_1.js sc_2.js sc_3.js cover.js cam.js lines.py mk_sfx.py; do cp "$f" "$D/${f%.*}_$1.${f##*.}"; done
cp $(ls fx_tab*.py | tail -1) "$D/"; m="mus_$(grep -oP "(?<=^SC=')\w+" lines.py).py"; cp "$m" "$D/"; cp "$m" ~/.claude/skills/thai-story-2d-video/scripts/
