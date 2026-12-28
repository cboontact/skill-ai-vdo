"""join.py OUT.png A.png B.png ...   check sheets under each other"""
import sys
from PIL import Image
I=[Image.open(x) for x in sys.argv[2:]]; o=Image.new('RGB',(max(i.width for i in I),sum(i.height+8 for i in I))); y=0
for i in I: o.paste(i,(0,y)); y+=i.height+8
o.save(sys.argv[1])
