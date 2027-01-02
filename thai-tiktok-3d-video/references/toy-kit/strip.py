import sys
from PIL import Image
a,z,st=map(int,sys.argv[1:4]); f=list(range(a,z,st)); n=12; s=Image.new('RGB',(n*200,-(-len(f)//n)*356))
for i,x in enumerate(f): s.paste(Image.open(f'frames/{x:05d}.jpg').resize((200,356)),(i%n*200,i//n*356))
s.save('test/strip.png')
