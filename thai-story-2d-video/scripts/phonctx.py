"""phonctx.py: the same comparison inside the real sentence. FILE.json = [[sentence with [word], [right spellings], [wrong spellings]], ...]; · in a spelling is a word border without sound"""
import sys,asyncio,json,re,os,hashlib,subprocess,numpy as np,edge_tts
from phon import FF,SR,V,mfcc,dtw
Z='\u200b'; cl=lambda s:re.sub(r'[\s\u200b.,!?…]','',s)
async def say(t,sem):
    p='vo/ph/'+hashlib.md5((V+t).encode()).hexdigest()[:12]
    if not os.path.exists(p+'.json'):
        async with sem:
            for k in range(4):
                try:
                    a=b'';m=[]
                    async for x in edge_tts.Communicate(t,V,boundary='WordBoundary').stream():
                        if x['type']=='audio': a+=x['data']
                        else: m.append([x['offset']/1e7,x['duration']/1e7,x['text']])
                    if a and m: break
                except Exception: await asyncio.sleep(1.5*(k+1))
        open(p+'.mp3','wb').write(a); json.dump(m,open(p+'.json','w',encoding='utf-8'),ensure_ascii=False)
    return np.frombuffer(subprocess.run([FF,'-v','error','-i',p+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32),json.load(open(p+'.json',encoding='utf-8'))
def cutw(x,m,i,n):  # time of characters i..i+n of the spoken text
    c=0;T=[]
    for s,d,w in m:
        k=len(cl(w)) or 1; T+=[(s+d*j/k,s+d*(j+1)/k) for j in range(k)]
    a,b=T[i][0],T[min(len(T),i+n)-1][1]; return x[int(max(0,a-.02)*SR):int((b+.05)*SR)],b-a
async def main():
    sem=asyncio.Semaphore(5)
    for q in json.load(open(sys.argv[1],encoding='utf-8')):
        t,g,b=q; pre,w,post=re.match(r'(.*)\[(.*)\](.*)',t).groups(); U=list(dict.fromkeys([w,*g,*b])); R=await asyncio.gather(*[say((pre+u+post).replace('·',Z),sem) for u in U]); C={u:cutw(x,m,len(cl(pre)),len(cl(u.replace('·','')))) for u,(x,m) in zip(U,R)}; M={u:mfcc(C[u][0]) for u in U}
        d=sorted((dtw(M[w],M[z]),k,z) for k,L in(('ok',g),('BAD',b)) for z in L if z!=w); print(f"{t[:46]} {C[w][1]:.2f}s ->",'  '.join(f"{'!' if k=='BAD' else ''}{z} {v:.2f}({C[z][1]:.2f})" for v,k,z in d),'' if d[0][1]=='ok' else '   <<< CHECK',flush=True)
if __name__=='__main__': asyncio.run(main())
