#!/bin/bash
# look.sh scene:sec...   the given moments with captions and the app mock, plus the cover, in test/all.png (own check only)
cd "$(dirname "$0")"; export PYTHONUTF8=1; P="$(cat venv.path)"; A=("$@"); n=${#A[@]}; h=$(((n+1)/2)); rm -f test/c1.png test/c2.png
bash mk.sh c1 "${A[@]:0:$h}" -- c2 "${A[@]:$h}"
"$P" -c "
from PIL import Image
I=[Image.open(f'test/{n}.png').convert('RGB') for n in('c1','c2')]; v=Image.open('test/cv.png').convert('RGB'); W=max(i.width for i in I); o=Image.new('RGB',(W+360,sum(i.height for i in I))); y=0
for i in I: o.paste(i,(0,y)); y+=i.height
o.paste(v,(W,0)); o.save('test/all.png')"
