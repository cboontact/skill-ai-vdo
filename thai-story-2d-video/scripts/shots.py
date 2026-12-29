import os
import subprocess,sys,imageio_ffmpeg
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
if not os.path.exists(sys.argv[1]): sys.exit("no such clip: "+sys.argv[1])
F=imageio_ffmpeg.get_ffmpeg_exe(); T=[2.3+i*4.0 for i in range(40)]
def g(t): b=subprocess.run([F,'-v','error','-ss',str(t),'-i',sys.argv[1],'-frames:v','1','-vf','scale=360:640','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; return Image.frombytes('RGB',(360,640),b) if len(b)==691200 else Image.new('RGB',(360,640))
with ThreadPoolExecutor(4) as e: I=list(e.map(g,T))
for k in(0,1):
    o=Image.new('RGB',(2520,1920))
    for i,x in enumerate(I[k*20:k*20+20]): o.paste(x,((i%7)*360,(i//7)*640))
    o.save(f'test/sh{k}.png')
