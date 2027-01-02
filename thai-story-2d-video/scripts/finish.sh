#!/bin/bash
# finish.sh "TITLE": full build, file checks, sheet of the finished clip (test/sh.png)
cd "$(dirname "$0")"; export PYTHONUTF8=1; P="$(cat venv.path)"
bash build.sh all "$1" > vo/fin.txt 2>&1; tail -2 vo/fin.txt | cut -c1-200; bash check_final.sh "$1.mp4" 2>&1 | grep -a "I: \|Peak\|identical"; "$P" shots.py "$1.mp4"
"$P" -c "
from PIL import Image;import os
F=[f'test/sh{i}.png' for i in range(4) if os.path.exists(f'test/sh{i}.png')]; I=[Image.open(f) for f in F]; o=Image.new('RGB',(I[0].width,sum(i.height for i in I))); y=0
for i in I: o.paste(i,(0,y)); y+=i.height
o.resize((1008,o.height*1008//o.width)).save('test/sh.png')"
