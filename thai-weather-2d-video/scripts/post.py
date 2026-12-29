"""post.py seg START END OUT.mp4 WORKERS   frames/ + subs/ -> video segment (2D clip: no film grade)"""
import sys,os,subprocess,json,imageio_ffmpeg
from multiprocessing import Pool
from PIL import Image
P0=json.load(open('project.json',encoding='utf-8')); FPS=P0.get('fps',24); NF=round(P0['duration']*FPS)
def one(f):
    im=Image.open(f'frames/{f:05d}.png').convert('RGB'); sp=f'subs/{f:05d}.png'
    if os.path.exists(sp): o=Image.open(sp).convert('RGBA'); im.paste(o,(0,1110),o)
    k=min(1,(NF-f)/(FPS/3))
    return (im if k>=1 else Image.eval(im,lambda v:int(v*k))).tobytes()
if __name__=='__main__':
    if sys.argv[1]=='test':
        for x in sys.argv[2:]: Image.frombytes('RGB',(1080,1920),one(int(x))).save(f'test/p_{int(x):05d}.png')
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',out],stdin=subprocess.PIPE)
        with Pool(int(sys.argv[5])) as P:
            for r in P.imap(one,range(a,b),chunksize=2): p.stdin.write(r)
        p.stdin.close(); p.wait(); sys.exit(p.returncode)
