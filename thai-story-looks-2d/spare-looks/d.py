import json,sys,base64,time,os
from playwright.sync_api import sync_playwright
W,H,N=[int(v) for v in sys.argv[1:4]]; out=sys.argv[4]
js='''const c=document.createElement('canvas');c.width=W;c.height=H;const G=c.getContext('webgl2',{preserveDrawingBuffer:true});
function sh(t,s){const o=G.createShader(t);G.shaderSource(o,s);G.compileShader(o);if(!G.getShaderParameter(o,35713))throw Error(G.getShaderInfoLog(o));return o}
const P=G.createProgram();G.attachShader(P,sh(35633,`#version 300 es
void main(){vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);gl_Position=vec4(p,0,1);}`));G.attachShader(P,sh(35632,F));G.linkProgram(P);if(!G.getProgramParameter(P,35714))throw Error(G.getProgramInfoLog(P));G.useProgram(P);
const u=(n,...v)=>G['uniform'+v.length+'f'](G.getUniformLocation(P,n),...v);
function pass(j,T){u('R',W,H);u('J',...j);u('cp',...C[0]);u('ct',...C[1]);u('fl',C[2]);u('bt',C[3]);G.enable(3089);G.scissor(0,T,W,H/24+1);G.drawArrays(4,0,3);const b=new Uint8Array(4);G.readPixels(0,0,1,1,6408,5121,b)}'''
C=[[[-1.3,1.75,6.2],[-.06,1.62,0],5.4,0],[[-.35,1.3,7.6],[.50,1.42,0],3.0,0],[[.35,1.1,8.2],[.36,1.50,0],3.1,1]][int(sys.argv[5])]
F=open('d.glsl',encoding='utf-8').read().replace('O=vec4(c,1.);}\n','c*=.62;c=c/(1.+max(c.r,max(c.g,c.b))*.28);c=pow(c,vec3(1./2.2));float y_=dot(c,vec3(.3,.6,.1));c=mix(vec3(y_),c,1.14);c=mix(c,c*c*(3.-2.*c),.55);vec2 v_=gl_FragCoord.xy/R-.5;c*=1.-.75*dot(v_,v_);O=vec4(c,1.);}\n')
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',args=['--use-angle=vulkan','--enable-gpu','--ignore-gpu-blocklist','--disable-gpu-watchdog']); pg=b.new_page(); pg.on('pageerror',lambda e:print('JS',e)); pg.set_content('<body></body>')
    k=time.time(); pg.add_script_tag(content=f'const C={json.dumps(C)},W={W},H={H},F={json.dumps(F)};'+js); print('compiled',round(time.time()-k,1),flush=True)
    import numpy as np,io; from PIL import Image; A=0
    for i in range(N):
        j=[((i*.7549+.3)%1)-.5,((i*.5698+.6)%1)-.5]
        for y in range(24): pg.evaluate(f'pass({json.dumps(j)},{y*H//24})')
        A=A+np.asarray(Image.open(io.BytesIO(base64.b64decode(pg.evaluate("c.toDataURL('image/png')").split(',')[1]))).convert('RGB'),float)
    Image.fromarray((A/N+.5).astype('uint8')).save(out); print('time',round(time.time()-k,1)); b.close()
