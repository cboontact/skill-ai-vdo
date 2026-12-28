"""post.py test FRAME= [...]  graded still(s) in test/  |  post.py seg START END OUT.mp4 WORKERS  graded, subtitled video segment"""
import numpy as np, sys, os, subprocess, json, imageio_ffmpeg
from multiprocessing import Pool
from PIL import Image, ImageFilter
FF=imageio_ffmpeg.get_ffmpeg_exe(); W,H=1080,1920; PJ=json.load(open('project.json',encoding='utf-8')); SCN=PJ['scenes']; NF=round(PJ['duration']*24); CUT=[round(s['start']*24) for s in SCN[1:]]; NT=6; SUBY=1110
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); R=np.sqrt(((xx-W/2)/(W/2))**2*.55+((yy-H*.46)/(H/2))**2*.75); VIG=(1-.34*np.clip(R-.45,0,1)**1.5)[...,None]
# subtle dark band behind subtitles keeps them readable on bright shots
BAND=(np.exp(-((yy-(SUBY+210))/190)**4))[...,None]
# look: (colour gain, saturation, bloom, exposure)
LOOKS={'space':((1.02,1.,1.),1.08,.10,1.03),'mystery':((1.06,1.03,1.0),1.18,.55,1.10),'deep':((1.,1.02,1.03),1.15,.75,1.12),'earth':((1.05,1.,.97),1.12,.40,1.12),'hologram':((1.,1.,1.02),1.12,.52,1.08),'lab':((1.0,1.01,1.01),1.18,.28,1.05),'sunny':((1.10,1.03,.93),1.14,.42,1.05)}
LK={i:s.get('look','mystery') for i,s in enumerate(SCN,1)}; G,SAT,BL,EXP=({i:LOOKS[l][k] for i,l in LK.items()} for k in range(4))
CLEAN={i for i,l in LK.items() if l=='space'}; FLASH={i:s.get('flash',1) for i,s in enumerate(SCN,1)}  # space: already sharp and graded by its renderer
def scene(f): return 1+sum(f>=c for c in CUT)
def zoomblur(im,amt,z):
    acc=np.zeros((H//2,W//2,3),np.float32); sm=im.resize((W//2,H//2),Image.BILINEAR); n=26
    for k in range(n):
        s=z*(1+amt*k/n); w,h=W/2/s,H/2/s; x,y=(W/2-w)/2,(H/2-h)*.42; acc+=np.asarray(sm.resize((W//2,H//2),Image.BILINEAR,box=(x,y,x+w,y+h)),np.float32)
    return Image.fromarray((acc/n).clip(0,255).astype(np.uint8)).resize((W,H),Image.BICUBIC)
def frame(f,src=None,sub=True):
    s=scene(f); im=Image.open(src or f'frames/{f:05d}.png').convert('RGB').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(*((1.2,25,2) if s in CLEAN else (1.6,55,2))))
    d=[f-c for c in CUT]; flash=0
    for x in d:
        if -NT<=x<0: u=(x+NT+1)/NT; im=zoomblur(im,.05+.34*u*u,1+.22*u**2); flash=.30*u**2
        elif 0<=x<NT: u=1-x/NT; im=zoomblur(im,.32*u*u+.004,1+.16*u**2); flash=.42*u**2
    a=np.asarray(im,np.float32)/255; lo=im.resize((W//4,H//4),Image.BILINEAR); l=np.asarray(lo,np.float32)/255; m=l.max(2,keepdims=True); hot=l*np.clip((m-.52)/.35,0,1)
    if LK[s] in('lab','sunny','mystery'): hot*=np.clip((m-l.min(2,keepdims=True))*2.2+.15,0,1)
    b=Image.fromarray((hot*255).clip(0,255).astype(np.uint8)); bl=sum(np.asarray(b.filter(ImageFilter.GaussianBlur(r)).resize((W,H),Image.BILINEAR),np.float32)/255*w for r,w in((3,.55),(9,.6),(26,.7)))
    a=1-(1-a)*(1-np.clip(bl*BL[s],0,1)); a*=np.array(G[s],np.float32)*EXP[s]
    if LK[s]=='sunny': a=1-(1-a.clip(0,1))*(1-.13*np.exp(-(((xx-820)/700)**2+((yy-250)/620)**2))[...,None]*np.array([1,.72,.35],np.float32))
    g=a.mean(2,keepdims=True); a=g+(a-g)*SAT[s]; a=a.clip(0,1.2); a=a-(.03 if s in CLEAN else .06)*np.sin(2*np.pi*a.clip(0,1)); a*=VIG
    flash*=FLASH[s]; a=a*(1-flash)+flash*np.array([.80,.97,1.],np.float32); sp=f'subs/{f:05d}.png'
    fi=min(1,(f+1)/3)*min(1,(NF-f)/10); a*=fi
    rng=np.random.default_rng(f); a+=np.repeat(np.repeat(rng.normal(0,.011,(H//2,W//2,1)),2,0),2,1)
    if sub and os.path.exists(sp):
        a*=1-(.30 if s in CLEAN else .20)*BAND; o=np.asarray(Image.open(sp).convert('RGBA'),np.float32)/255; al=o[...,3:]; a[SUBY:SUBY+420]=a[SUBY:SUBY+420]*(1-al)+o[...,:3]*al*fi
    return (a.clip(0,1)*255+.5).astype(np.uint8)
def one(f): return frame(f).tobytes()
if __name__=='__main__':
    if sys.argv[1]=='test':
        for x in sys.argv[2:]: f,src=x.split('='); Image.fromarray(frame(int(f),src or None)).save(f'test/p_{int(f):05d}.png')
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','19','-maxrate','18M','-bufsize','30M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',out],stdin=subprocess.PIPE)
        with Pool(int(sys.argv[5]) if len(sys.argv)>5 else 6) as P:
            for r in P.imap(one,range(a,b),chunksize=2): p.stdin.write(r)
        p.stdin.close(); p.wait(); print('ok',out,p.returncode)
