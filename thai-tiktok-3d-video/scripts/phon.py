"""phon.py: does the voice read a word the way it should? Each word is spoken in the same sentence next to spellings that can only be read one way; the sounds are compared (0 = same).
   phon.py "WORD=right1,right2|wrong1,wrong2" ...      prints the distance to each spelling; the smallest should be a right one"""
import sys,asyncio,re,os,hashlib,subprocess,numpy as np,edge_tts,imageio_ffmpeg,json
from scipy.fft import dct
FF=imageio_ffmpeg.get_ffmpeg_exe(); SR=16000; V='th-TH-NiwatNeural'; os.makedirs('vo/ph',exist_ok=True)
A,B='เขาพูดว่า ',' แล้วก็ไป'
async def say(w,sem):
    p='vo/ph/'+hashlib.md5((V+A+w+B).encode()).hexdigest()[:12]
    if not os.path.exists(p+'.json'):
        async with sem:
            for k in range(4):
                try:
                    a=b'';m=[]
                    async for x in edge_tts.Communicate(A+w+B,V,boundary='WordBoundary').stream():
                        if x['type']=='audio': a+=x['data']
                        else: m.append([x['offset']/1e7,x['duration']/1e7,x['text']])
                    if a and m: break
                except Exception: await asyncio.sleep(1.5*(k+1))
        open(p+'.mp3','wb').write(a); json.dump(m,open(p+'.json','w',encoding='utf-8'),ensure_ascii=False)
    m=json.load(open(p+'.json',encoding='utf-8')); s=[q for q,x in enumerate(m) if x[2].startswith('ว่า') or x[2].endswith('ว่า')][0]; e=[q for q,x in enumerate(m) if x[2].startswith('แล้ว') and q>s][0]
    x=np.frombuffer(subprocess.run([FF,'-v','error','-i',p+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32); return x[int((m[s][0]+m[s][1]-.03)*SR):int((m[e][0]+.06)*SR)],m[e][0]-m[s][0]-m[s][1]
def mfcc(x):
    n,h=400,80; w=np.hanning(n); F=np.array([np.abs(np.fft.rfft(x[i:i+n]*w,512))**2 for i in range(0,len(x)-n,h)]); mel=lambda f:2595*np.log10(1+f/700); c=700*(10**(np.linspace(mel(80),mel(7600),34)/2595)-1); b=np.floor(513*c/SR).astype(int); M=np.zeros((32,257))
    for i in range(32): M[i,b[i]:b[i+1]+1]=np.linspace(0,1,b[i+1]-b[i]+1); M[i,b[i+1]:b[i+2]+1]=np.linspace(1,0,b[i+2]-b[i+1]+1)
    E=np.log(F@M.T+1e-7); C=dct(E,axis=1,norm='ortho')[:,:14]; C[:,0]*=.35; return C
def dtw(a,b):
    D=np.sqrt(((a[:,None]-b[None])**2).sum(2)); n,m=D.shape; G=np.full((n+1,m+1),1e9); G[0,0]=0
    for i in range(1,n+1):
        for j in range(max(1,int(i*m/n)-22),min(m,int(i*m/n)+22)+1): G[i,j]=D[i-1,j-1]+min(G[i-1,j],G[i,j-1],G[i-1,j-1])
    return G[n,m]/(n+m)
async def main():
    sem=asyncio.Semaphore(5); L=[]
    for a in sys.argv[1:]: w,r=a.split('='); g,_,b=r.partition('|'); L.append((w,g.split(','),[z for z in b.split(',') if z]))
    U={w for w,g,b in L for w in[w,*g,*b]}; R=dict(zip(U,await asyncio.gather(*[say(u.replace('·','\u200b'),sem) for u in U]))); M={u:mfcc(R[u][0]) for u in U}
    for w,g,b in L:
        d=[(dtw(M[w],M[z]),k,z) for k,q in(('ok',g),('BAD',b)) for z in q]; best=min(d); print(f"{w} {R[w][1]:.2f}s ->",'  '.join(f"{'!' if k=='BAD' else ''}{z} {x:.2f} ({R[z][1]:.2f}s)" for x,k,z in sorted(d)),'' if best[1]=='ok' and best[0]<.9 else '   <<< CHECK')
if __name__=='__main__': asyncio.run(main())
