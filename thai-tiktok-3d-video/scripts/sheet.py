import sys,glob
from PIL import Image
f=sys.argv[2:];h=int(800);ims=[Image.open(x).convert('RGB') for x in f];ims=[i.resize((int(i.width*h/i.height),h)) for i in ims]
s=Image.new('RGB',(sum(i.width for i in ims)+6*len(ims),h));x=0
for i in ims:s.paste(i,(x,0));x+=i.width+6
s.save(sys.argv[1])
