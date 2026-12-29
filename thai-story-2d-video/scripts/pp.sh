# pp.sh OUT "JS" "JS"...  several stills side by side
export PYTHONUTF8=1; cd "$(dirname "$0")"; P="$(cat venv.path)"; o=$1; shift; n=0; for j in "$@"; do n=$((n+1)); "$P" pose.py . test/_p$n.png "$j" 2>&1 | grep -E "^JS|Error:" | head -3 & [ $((n%3)) = 0 ] && wait; done; wait
"$P" -c "
from PIL import Image;import sys
n=$n;I=[Image.open(f'test/_p{i+1}.png').resize((540,960)) for i in range(n)];o=Image.new('RGB',(540*min(3,n),960*((n+2)//3)))
for i,x in enumerate(I): o.paste(x,((i%3)*540,(i//3)*960))
o.save('test/$o.png')"
