#!/bin/bash
# build.sh voices VOICE...   samples of the whole script -> vo/sample_*.mp3
# build.sh still [FRAME...]  voice + stills (default two per scene) -> test/sheet.png
# build.sh all OUT.mp4       everything -> finished clip
cd "$(dirname "$0")"; PY="$(cat venv.path)"; export PYTHONUTF8=1; m=$1; shift
voice() { "$PY" mkproject.py >/dev/null && "$PY" narrate.py sample "$("$PY" -c "import json;print(json.load(open('script.json',encoding='utf-8'))['voice'])")" && "$PY" mkproject.py && "$PY" narrate.py build && "$PY" mk_sfx.py && "$PY" mkproject.py >/dev/null && "$PY" read_check.py && node split_check.js; }
case $m in
voices) "$PY" mkproject.py >/dev/null; for v in "$@"; do "$PY" narrate.py sample $v & done; wait; "$PY" pause_check.py "$@";;
still) voice || exit 1; rm -f test/f_*; F="$*"; [ -n "$F" ] || F=$("$PY" -c "
import json
for s in json.load(open('project.json',encoding='utf-8'))['scenes']: print(round((s['start']*.45+s['end']*.55)*30),round((s['end']-.7)*30))"); "$PY" render2d.py $F && "$PY" sheet.py test/sheet.png test/f_*.png;;
all) voice || exit 1; rm -f subs/*.png frames/*.png; "$PY" render2d.py all & a=$!; "$PY" subs.py & b=$!; "$PY" audio.py & c=$!; wait $a && wait $b && wait $c && "$PY" finish.py "$1";;
esac
