import sys;from PIL import Image
L=[Image.open(f'test/{i}.png').convert('RGB') for i in sys.argv[2:]];o=Image.new('RGB',(max(i.width for i in L),sum(i.height for i in L)));y=0
for i in L:o.paste(i,(0,y));y+=i.height
o.save(f'test/{sys.argv[1]}.png')
