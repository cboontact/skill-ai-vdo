import glob,sys
from PIL import Image
f=sorted(glob.glob('test/b_*.jpg')); n=int(sys.argv[1]) if len(sys.argv)>1 else 5; w=360
s=Image.new('RGB',(n*w,-(-len(f)//n)*640)); [s.paste(Image.open(x).resize((w,640)),(i%n*w,i//n*640)) for i,x in enumerate(f)]; s.save('test/sheet.png')
