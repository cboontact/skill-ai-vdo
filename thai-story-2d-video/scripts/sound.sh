#!/bin/bash
# sound.sh: effects list, score, cover and all sound checks of a clip in one go
cd "$(dirname "$0")"; export PYTHONUTF8=1; P="$(cat venv.path)"
"$P" mk_sfx.py && "$P" mkproject.py >/dev/null && "$P" fresh_check.py | tail -2
("$P" audio.py 2>&1 | tail -7 | grep -v "vs bed\|^peak" | cut -c1-300) & (bash build.sh cover 2>&1 | tail -3;"$P" -c "from PIL import Image;Image.open('cover.png').resize((360,640)).save('test/cv.png')") & wait
for i in 0 1 2; do "$P" fxcheck.py $i 3 > test/f$i.txt 2>&1 & done; wait; cat test/f?.txt | awk '$3<-29||$3>-13{print $1,$3,$6,$8}'
