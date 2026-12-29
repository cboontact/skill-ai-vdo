"""Word-pop subtitles: project.json + vo/words.json -> subs/*.png (one transparent PNG per frame that has text).
Markup in scene["subs"]: ; next caption  / new line  | next word group  * yellow keyword  trailing _ adds a space
Every spoken word has to appear, in order; the assert below stops on any mismatch."""
import json, sys, os, asyncio, base64
from playwright.async_api import async_playwright
P = json.load(open('project.json', encoding='utf-8')); SD = 'subs'; os.makedirs(SD, exist_ok=True); FPS = P.get('fps', 24); NF = round(P['duration'] * FPS); FR = [int(x) for x in sys.argv[1:]] or range(NF)  # subs.py FRAME... makes only those
W = json.load(open('vo/words.json', encoding='utf-8')); C = {i: s['subs'] for i, s in enumerate(P['scenes'], 1)}
out=[]
for s in range(1,len(C)+1):
    ch=[]
    for _,a,b,t in [(*w[:3],w[3].replace(' ','')) for w in W if w[0]==s]: ch+=[(c,a+(b-a)*k/len(t),b) for k,c in enumerate(t)]
    p=0
    for chunk in C[s].split(';'):
        L=[]
        for line in chunk.split('/'):
            l=[]
            for w in line.split('|'):
                k=w.startswith('*'); w=w.lstrip('*'); sp=w.endswith('_'); w=w.rstrip('_'); n=len(w.replace('...','')); assert ''.join(c[0] for c in ch[p:p+n])==w.replace('...',''),(w,''.join(c[0] for c in ch[p:p+n])); l.append(dict(t=w,k=k,sp=sp,a=ch[p][1])); e=ch[p+n-1][2]; p+=n
            L.append(l)
        out.append(dict(a=L[0][0]['a']-.04,b=e,L=L,s=s))
    assert p==len(ch),(s,p,len(ch))
for i,c in enumerate(out): nx=out[i+1]['a'] if i+1<len(out) else P['duration']; c['e']=min(nx,c['b']+.45)
json.dump(out,open(SD+'/chunks.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
H='''<style>@font-face{font-family:K;src:url(data:font/ttf;base64,%s)}*{margin:0}body{width:1080px;height:420px;background:transparent;font:800 80px/1.32 K;text-align:center;overflow:hidden}
#b,#f{position:absolute;left:60px;width:840px;top:50%%;transform:translateY(-50%%)}.l{white-space:nowrap}.w{display:inline-block;color:#fff}#b .w{color:#07141a;-webkit-text-stroke:14px #07141a;filter:drop-shadow(0 6px 5px rgba(0,0,0,.55))}#f .k{color:#ffdd1f}.sp{margin-right:26px}</style><div id=b></div><div id=f></div>
<script>const C=%s;let cur=-1;const BB=['b','f'].map(x=>document.getElementById(x));function mk(i){BB.forEach(B=>{B.innerHTML='';C[i].L.forEach(l=>{const d=document.createElement('div');d.className='l';l.forEach(w=>{const s=document.createElement('span');s.className='w'+(w.k?' k':'')+(w.sp?' sp':'');s.textContent=w.t;s._a=w.a;s._k=w.k;d.appendChild(s)});B.appendChild(d)})})}
function draw(t){let i=C.findIndex(c=>t>=c.a&&t<c.e);if(i!=cur){cur=i;if(i<0){BB.forEach(B=>B.innerHTML='');return ''}mk(i)}if(i<0)return '';let key=i+'';const out=Math.min(1,(C[i].e-t)/.10);document.querySelectorAll('.w').forEach(s=>{const x=(t-s._a+.04)/.26;let k=x<=0?0:x>=1?1:1+Math.sin(x*Math.PI*1.0)*(s._k?.30:.17)*(1-x*.2)-Math.pow(1-x,3)*.75;s.style.transform='translateY('+(x<1?(1-Math.max(0,x))*22:0)+'px) scale('+Math.max(k,.01)+')';s.style.opacity=x<=0?0:Math.min(1,x*4)*out;key+='|'+Math.max(0,Math.min(1,x)).toFixed(3)});return key+'/'+out.toFixed(3)}
function maxw(){return Math.max(...C.map((c,i)=>{mk(i);cur=-1;return Math.max(...[...document.querySelectorAll('.l')].map(l=>{const r=[...l.children].map(e=>e.getBoundingClientRect());return r.at(-1).right-r[0].left}))}))}</script>'''
async def main():
    html=H%(base64.b64encode(open('Kanit-ExtraBold.ttf','rb').read()).decode(),json.dumps(out,ensure_ascii=False))
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='msedge' if sys.platform=='win32' else 'chrome')
        async def work(k,K):
            pg=await b.new_page(viewport=dict(width=1080,height=420)); await pg.set_content(html); await pg.evaluate('document.fonts.ready'); 
            if k==0: print('widest line (keep under 840 px)',await pg.evaluate('maxw()'))
            last = None; n = len(FR)
            for f in FR[k * n // K:(k + 1) * n // K]:
                fp=f'{SD}/{f:05d}.png'
                key = await pg.evaluate(f'draw({(f+.5)/FPS})')
                if key:  # a picture that has not changed is not taken again
                    if key != last: shot = await pg.screenshot(omit_background=True); last = key
                    open(fp, 'wb').write(shot)
                elif os.path.exists(fp): os.remove(fp)
        await asyncio.gather(*[work(k,5) for k in range(5)]); await b.close()
asyncio.run(main())
