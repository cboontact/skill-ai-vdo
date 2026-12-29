#!/bin/bash
# build.sh voice                     script -> narration, word times, sound effects, scene.js; checks cues
# build.sh listen                    writes down what the voice really says: read every line against the script before "all"
# build.sh check NAME scene:sec ...  stills under a mock of TikTok's interface -> test/NAME.png (7 per sheet reads well)
# build.sh cover                     cover.js -> cover.png
# build.sh all "TITLE"               everything -> TITLE.mp4 (3:47 min for a 2:51 clip on the user's PC; run in the background)
# build.sh deliver "TITLE"           TITLE.mp4 + cover.png + caption.txt -> ../คลิปพร้อมโพสต์/NN TITLE/
cd "$(dirname "$0")"; PY="$(cat venv.path)"; export PYTHONUTF8=1; m=$1; shift
js() { cat base.js lib.js lib[2-9]*.js scenes.js > scene.js; }
voice() { js; V=$("$PY" mk_script.py; "$PY" -c "import json;print(json.load(open('script.json',encoding='utf-8'))['voice'])" | tr -d '\r'); case "$V" in *DIFF*) echo "$V"; return 1;; esac
 "$PY" mkproject.py >/dev/null && "$PY" narrate.py sample "$V" >/dev/null && "$PY" mkproject.py && "$PY" narrate.py build && "$PY" read_check.py && node split_check.js && "$PY" mk_sfx.py && "$PY" mkproject.py >/dev/null && "$PY" cues.py; }
case $m in
voice) voice;;
check) js; "$PY" cues.py || exit 1; n=$1; shift; "$PY" tiktok_check.py "test/$n.png" "$@";;
listen) for r in "1 4" "5 8" "9 12" "13 99"; do "$PY" asr.py $r > vo/asr_${r% *}.txt 2>&1 & done; wait; cat vo/asr_1.txt vo/asr_5.txt vo/asr_9.txt vo/asr_13.txt;;
cover) js; "$PY" cover.py cover.png;;
all) voice || exit 1; [ -n "$REUSE" ] || "$PY" fresh_check.py || exit 1; rm -f subs/*.png frames/*.png; "$PY" render2d.py all & a=$!; "$PY" subs.py & b=$!; "$PY" audio.py & c=$!; wait $a && wait $b && wait $c && "$PY" finish.py "$1.mp4";;
deliver) [ -e "$1.mp4" ] || { echo "no $1.mp4"; exit 1; }; P="../คลิปพร้อมโพสต์"; [ "$(basename "$(dirname "$PWD")")" != work ] || P="../$P"; mkdir -p "$P"; n=$(ls "$P" | grep -oE '^[0-9]+' | sort -n | tail -1); D="$P/$(printf %02d $((10#${n:-0}+1))) $1"; mkdir "$D" && mv -n "$1.mp4" "$D/" && cp cover.png "$D/ปก $1.png" && cp caption.txt "$D/แคปชันโพสต์.txt" && ls -la "$D";;
*) sed -n 2,7p "$0";;
esac
