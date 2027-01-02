#!/bin/bash
# jn.sh: sc_head + sc_x + sc_1 + sc_2 (+ sc_3) -> scenes.js, camera, scene.js
cd "$(dirname "$0")"; export PYTHONUTF8=1; P="$(cat venv.path)"
"$P" -c "
import os
r=lambda f:open(f,encoding='utf8').read() if os.path.exists(f) else ''
open('sc_a.js','w',encoding='utf8').write(r('sc_head.js')+r('sc_x.js')+r('sc_1.js')); open('sc_b.js','w',encoding='utf8').write(r('sc_2.js')+r('sc_3.js'))"
"$P" mkcam.py; cat sc_a.js sc_b.js > sc.js; { cat sc.js; echo '];'; cat cam.js motion.js; } > scenes.js; cat base.js lib.js lib[2-9]*.js scenes.js > scene.js; node --check scene.js
