#version 300 es
precision highp float; precision highp int;
out vec4 O;
uniform vec2 R,J,sh; uniform float T,fl,infall,diskG,skyG,RI,RO; uniform vec3 cp; uniform mat3 cb;
uniform int mode;               // bit0 black hole, bit1 astronaut, bit2 earth, bit3 window
uniform vec3 aP; uniform mat3 aM; uniform float aS,aK,aGlow,aBlink,aDial,aClock; uniform vec3 aTint; uniform float aCut;
uniform vec3 lE,lH,rE,rH,lK,lF,rK,rF;       // elbows, hands, knees, feet (body space)
uniform vec3 L1,C1,L2,C2,amb; uniform vec4 eS; uniform vec3 eL; uniform float eR;
#define PI 3.14159265
float h1(float n){return fract(sin(n)*43758.5453);}
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
vec3 h33(vec3 p){p=vec3(dot(p,vec3(127.1,311.7,74.7)),dot(p,vec3(269.5,183.3,246.1)),dot(p,vec3(113.5,271.9,124.6)));return fract(sin(p)*43758.5453);}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*f*(f*(f*6.-15.)+10.);
 return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p,int o){float a=.5,s=0.;for(int i=0;i<o;i++){s+=a*ns(p);p=p*2.03+vec3(7.1,3.3,5.7);a*=.5;}return s;}
// ---------- sky
vec3 stars(vec3 d,float S,float w,float dens,float g){vec3 p=d*S,c=floor(p),r=h33(c);if(r.x>dens)return vec3(0);
 vec3 q=normalize(c+.25+.5*h33(c+9.));float a=length(d-q)/w;float b=pow(h1(dot(c,vec3(1.3,7.7,3.1))),5.)*.95+.05;
 return exp(-a*a)*b*g*mix(vec3(1.,.72,.48),vec3(.62,.8,1.),r.z);}
vec3 sky(vec3 d){
 vec3 n=normalize(vec3(.42,.80,-.42));float m=dot(d,n);float f=fbm(d*3.+2.,5),f2=fbm(d*7.5+9.,4);
 float band=exp(-m*m*9.);float dust=smoothstep(.42,.72,fbm(d*5.+vec3(3,8,1),5))*exp(-m*m*40.);
 vec3 c=vec3(.0015,.0025,.006)+band*(f*f*f*vec3(.055,.045,.062)+f2*f2*f*f*vec3(.13,.055,.035));c*=1.-.85*dust;
 c+=pow(f,6.)*vec3(.02,.08,.15)*1.0;
 c+=stars(d,34.,.0013,.42,2.6)+stars(d,80.,.0009,.40,1.1)+stars(d,150.,.0007,.45*(.3+band),.7)+stars(d,11.,.0022,.14,5.);
 return c*skyG;}
// ---------- accretion disk
float dn(float r,float a,float s){vec2 u=vec2(cos(a),sin(a));
 float n=fbm(vec3(r*1.7+s,u*1.5),3)*.55+fbm(vec3(r*6.+s,u*2.6),4)*.45; float w=ns(vec3(r*17.+s,u*3.4)); return smoothstep(.30,.72,n)*.86+w*.2*smoothstep(.3,.6,n);}
vec4 disk(vec3 p,vec3 v){float r=length(p.xz),a=atan(p.z,p.x),om=2.6*pow(r,-1.5),P=26.;float d=0.;
 for(int k=0;k<2;k++){float ph=fract(T/P+.5*float(k)+.13);d+=dn(r,a-om*(ph-.2)*P,float(k)*31.)*(1.-abs(2.*ph-1.));}
 float e=smoothstep(RI,RI+.35,r)*(1.-smoothstep(RO*.52,RO,r));
 vec3 u=normalize(vec3(-p.z,0,p.x));float be=sqrt(.5/max(r-1.,.6));float g=sqrt(max(1.-be*be,.05))/(1.+be*dot(u,normalize(v)))*sqrt(max(1.-1./r,.02));
 float I=pow(RI/r,1.9)*(.25+1.5*d*d)*pow(clamp(g*1.25,.25,2.2),2.3);
 float q=clamp(I*1.1,0.,1.);vec3 c=mix(vec3(1.,.20,.035),mix(vec3(1.,.50,.16),vec3(1.,.84,.62),smoothstep(.35,1.,q)),smoothstep(.02,.45,q));
 float al=clamp(e*(d*1.5+.10),0.,1.);return vec4(c*I*5.2*diskG,al*.96);}
vec3 trace(vec3 ro,vec3 rd,int N){
 vec3 x=ro,v=rd,col=vec3(0);float tr=1.,r=length(x);
 if(infall>0.){vec3 er=ro/r;float be=sqrt(1./r)*infall,nr=dot(rd,er),E=1.+be*nr;if(E<=.02)return col;v=((nr+be)*er+rd-nr*er)/E;}
 vec3 hh=cross(x,v);float h2=dot(hh,hh),RX=max(26.,r+3.);
 for(int i=0;i<N;i++){
  float dt=r*(r<5.?.075:.13);if(r<1.2)dt=max(r*.05,.004);dt/=max(length(v),.6);
  vec3 a=-1.5*h2*x/(r*r*r*r*r);vec3 vh=v+a*dt*.5,y=x+vh*dt;float s=length(y);v=vh-1.5*h2*y/(s*s*s*s*s)*dt*.5;
  if(x.y*y.y<0.){vec3 p=mix(x,y,x.y/(x.y-y.y));float q=length(p.xz);if(q>RI&&q<RO){vec4 c=disk(p,v);col+=tr*c.a*c.rgb;tr*=1.-c.a;}}
  // thin hot haze hugging the disk
  float hz=exp(-abs(y.y)*7.)*smoothstep(RI*.9,RI+1.,s)*(1.-smoothstep(RO*.4,RO*.9,s));col+=tr*hz*dt*vec3(1.,.42,.13)*.030*diskG*pow(RI/s,1.2)*3.;
  x=y;r=s;if(r<1.&&dot(x,v)<0.)return col;if(r<.02)return col;
  if(r>RX&&dot(x,v)>0.)return col+tr*sky(normalize(v));if(tr<.01)return col;}
 return r>3.?col+tr*sky(normalize(v)):col;}
// ---------- astronaut (height about 2, faces +z)
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float rb(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float gh;
float cap(vec3 p,vec3 a,vec3 b,float ra,float rbb){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);gh=h;return length(pa-ba*h)-mix(ra,rbb,h);}
float gst; // stripe parameter
vec2 mn(vec2 a,vec2 b){return a.x<b.x?a:b;}
vec2 armM(vec3 p,vec3 s,vec3 e,vec3 h){
 float u=cap(p,s,e,.108,.094);float hu=gh;u-=.0055*sin(hu*34.)*smoothstep(.35,1.,hu);
 vec3 w=mix(e,h,.88);float l=cap(p,e,w,.094,.078);float hl=gh;l-=.005*sin(hl*30.+1.)*smoothstep(.75,0.,hl);
 vec2 o=vec2(smin(u,l,.05),1.);gst=abs(u)<abs(l)?hu:9.;
 o=mn(o,vec2(cap(p,mix(e,h,.86),mix(e,h,.93),.090,.088)-.004,3.));
 vec3 d=normalize(h-e),sd=normalize(cross(d,vec3(.2,.3,1.)));
 float g=cap(p,mix(e,h,.95),h+d*.05,.074,.070);g=smin(g,cap(p,h+d*.05,h+d*.135,.052,.036),.05);g=smin(g,cap(p,h+sd*.03,h+sd*.085+d*.075,.034,.026),.035);
 return mn(o,vec2(g,4.));}
vec2 legM(vec3 p,vec3 s,vec3 k,vec3 f){
 float u=cap(p,s,k,.138,.108);float hu=gh;u-=.006*sin(hu*36.)*smoothstep(.55,1.,hu);
 float l=cap(p,k,mix(k,f,.93),.108,.094);float hl=gh;l-=.006*sin(hl*32.+1.)*smoothstep(.5,0.,hl);
 vec2 o=vec2(smin(u,l,.05),1.);float st=abs(u)<abs(l)?hu:9.;if(o.x<.05)gst=st;
 o=mn(o,vec2(cap(p,mix(k,f,.86),mix(k,f,.92),.108,.106),3.));
 vec3 d=normalize(f-k),fw=normalize(vec3(0,.05,1)-d*dot(vec3(0,.05,1),d));
 float b=cap(p,f+d*.02,f+d*.03+fw*.15,.088,.076);b=smin(b,cap(p,mix(k,f,.95),f+d*.02,.10,.092),.05);
 float so=cap(p,f+d*.075+fw*.0,f+d*.07+fw*.16,.074,.068);
 return mn(o,mn(vec2(b,4.),vec2(so,6.)));}
const vec3 HC=vec3(0,.72,.03);
vec2 body(vec3 p){
 vec2 o;gst=9.;
 float t=rb(p-vec3(0,.17,0),vec3(.235,.29,.155),.13);t=smin(t,rb(p-vec3(0,-.14,0),vec3(.20,.13,.145),.12),.08);
 t-=.004*sin(p.y*60.)*smoothstep(.02,-.10,p.y)*smoothstep(-.26,-.2,p.y);
 t=smin(t,length(p-vec3(.25,.35,0))-.125,.07);t=smin(t,length(p-vec3(-.25,.35,0))-.125,.07);
 o=vec2(t,1.);
 vec2 a=p.x>0.?armM(p,vec3(.28,.35,0),lE,lH):armM(p,vec3(-.28,.35,0),rE,rH);float sa=a.x<o.x+.012?gst:9.;
 o=vec2(a.y<1.5?smin(o.x,a.x,.05):min(o.x,a.x),a.x<o.x?a.y:o.y);
 vec2 a2=p.x>0.?armM(p,vec3(-.28,.35,0),rE,rH):armM(p,vec3(.28,.35,0),lE,lH);float sb=a2.x<o.x?gst:9.;if(a2.x<o.x){o=a2;sa=sb;}
 gst=9.;float tb=o.x;vec2 g=p.x>0.?legM(p,vec3(.125,-.20,0),lK,lF):legM(p,vec3(-.125,-.20,0),rK,rF);float sg=g.x<tb+.02?gst:9.;
 vec2 g2=p.x>0.?legM(p,vec3(-.125,-.20,0),rK,rF):legM(p,vec3(.125,-.20,0),lK,lF);if(g2.x<g.x)g=g2;
 o=vec2(g.y<1.5?smin(o.x,g.x,.05):min(o.x,g.x),g.x<o.x?g.y:o.y);
 gst=sa<8.?sa:(sg<8.?sg+10.:9.);
 // pack
 float k=rb(p-vec3(0,.24,-.29),vec3(.235,.34,.125),.06);k=max(k,-rb(p-vec3(0,.24,-.43),vec3(.15,.012,.03),.005));k=min(k,rb(p-vec3(0,.62,-.27),vec3(.17,.07,.09),.04));
 o=mn(o,vec2(k,8.));
 o=mn(o,vec2(rb(p-vec3(.20,.10,-.33),vec3(.055,.20,.10),.04),3.));o=mn(o,vec2(rb(p-vec3(-.20,.10,-.33),vec3(.055,.20,.10),.04),3.));
 o=mn(o,vec2(length(p-vec3(.12,.70,-.27))-.032,5.));
 // chest unit
 o=mn(o,vec2(rb(p-vec3(0,.16,.175),vec3(.125,.085,.05),.02),8.));o=mn(o,vec2(rb(p-vec3(.05,.185,.225),vec3(.045,.022,.008),.004),7.));
 o=mn(o,vec2(length(p-vec3(-.055,.185,.225))-.016,9.));o=mn(o,vec2(length(p-vec3(-.055,.125,.222))-.022,3.));o=mn(o,vec2(length(p-vec3(.045,.125,.222))-.022,3.));
 // hoses
 {vec3 q=p;q.x=abs(q.x);float hs=cap(q,vec3(.09,.09,.20),vec3(.20,.0,.15),.022,.022);hs=min(hs,cap(q,vec3(.20,.0,.15),vec3(.25,.05,-.15),.022,.022));o=mn(o,vec2(hs,3.));}
 // neck ring and helmet
 {vec3 q=p-vec3(0,.485,.01);vec2 w=vec2(length(q.xz)-.175,q.y);o=mn(o,vec2(length(w)-.034,3.));}
 {vec3 q=p-HC;float d=length(q)-.262;vec2 e=vec2(q.x/.205,(q.y-.005)/.158);float m=length(e);float mat=1.5;
  if(q.z>0.){if(m<1.){mat=2.;d+=.004;}else if(m<1.13){mat=3.;d-=.010*smoothstep(1.13,1.08,m);}}o=mn(o,vec2(d,mat));
  vec3 s=vec3(abs(q.x),q.yz);o=mn(o,vec2(cap(s,vec3(.255,.0,.0),vec3(.275,.0,.0),.055,.045),3.));o=mn(o,vec2(rb(s-vec3(.262,.10,.06),vec3(.022,.03,.05),.012),3.));o=mn(o,vec2(length(s-vec3(.262,.10,.108))-.020,aDial>1.5?9.:3.));}
 if(aDial>0.){vec3 c=mix(lE,lH,.60)+vec3(0,.0,.085);vec3 q=p-c;float d=max(length(q.xy)-.108,abs(q.z)-.026)-.008;float dd=max(length(q.xy)-.092,abs(q.z-.03)-.006);o=mn(o,vec2(d,3.));o=mn(o,vec2(dd,10.));}
 return o;}
// aK = tidal stretch: feet are pulled further than the head
float sLat;
vec3 unst(vec3 p){sLat=1.;if(aK<=0.)return p;float w=max(1.-p.y,0.),k=aK;float d=(-1.+sqrt(1.+4.*k*w))/(2.*k);sLat=1./(1.+1.15*k*d*d*.5);float cx=0.;return vec3(p.x/sLat,p.y>1.?p.y:1.-d,p.z/sLat);}
vec2 mapA(vec3 p){vec3 q=(p-aP)*aM/aS;q=unst(q);vec2 o=body(q);o.x*=sLat*aS*(aK>0.?.8:1.);return o;}
vec3 nrm(vec3 p,float e){vec2 k=vec2(1,-1)*e;return normalize(k.xyy*mapA(p+k.xyy).x+k.yyx*mapA(p+k.yyx).x+k.yxy*mapA(p+k.yxy).x+k.xxx*mapA(p+k.xxx).x);}
float ggx(float nh,float a){float a2=a*a;float d=nh*nh*(a2-1.)+1.;return a2/(PI*d*d);}
vec3 dial(vec2 q){float r=length(q)/.092,a=atan(q.x,q.y);vec3 c=vec3(.004,.016,.024)*(1.3-r);float px=.012;
 float s=fract(a/(2.*PI)*12.+.5)-.5;c+=vec3(.25,.9,1.)*smoothstep(.10,.05,abs(s)*r)*smoothstep(.76,.79,r)*smoothstep(.94,.91,r)*1.4;
 float s2=fract(a/(2.*PI)*60.+.5)-.5;c+=vec3(.2,.7,.9)*smoothstep(.25,.1,abs(s2))*smoothstep(.85,.87,r)*smoothstep(.94,.92,r)*.6;
 vec2 u=q/.092;float tick=floor(aClock)+smoothstep(0.,.12,fract(aClock));
 for(int i=0;i<3;i++){float an=i==0?tick/60.*2.*PI:(i==1?.62:5.3),len=i==0?.80:(i==1?.68:.44),w=i==0?.018:(i==1?.034:.045);vec2 d=vec2(sin(an),cos(an));float t=dot(u,d);float ds=length(u-d*clamp(t,i==0?-.15:0.,len))-w;
  c=mix(c,(i==0?vec3(1.,.42,.05)*3.2:vec3(.85,1.,1.)*1.9),smoothstep(px,-px,ds));}
 c+=vec3(1.,.5,.1)*2.*smoothstep(.07,.05,r);return c;}
vec3 suit(vec3 p,vec3 rd,vec2 m,float px){
 vec3 q0=(p-aP)*aM/aS,q=unst(q0);body(q);float st=gst;float e=.0016*aS;vec3 n=nrm(p,max(e,px));
 int id=int(m.y+.01);bool shell=m.y>1.4&&m.y<1.6;vec3 al=vec3(.56,.57,.59);float ro=.72,me=0.,f0=.04;vec3 em=vec3(0);
 if(id==1&&!shell){vec3 b=vec3(ns(q*22.),ns(q*22.+5.),ns(q*22.+11.))-.5;vec3 b2=vec3(ns(q*60.),ns(q*60.+5.),ns(q*60.+11.))-.5;n=normalize(n+aM*(b*.17+b2*.15));al*=.93+.10*ns(q*9.);
  if(st>.30&&st<.47)al=vec3(.62,.075,.012);if(st>10.42&&st<10.52)al=vec3(.72,.10,.02);if(abs(q.x)<.24&&abs(q.y+.045)<.010)al*=.45;}
 else if(shell){al=vec3(.60);ro=.24;}
 else if(id==2){ro=.06;}
 else if(id==3){al=vec3(.36,.37,.39);ro=.34;me=.85;}
 else if(id==4){al=vec3(.20,.21,.23);ro=.75;n=normalize(n+aM*(vec3(ns(q*70.),ns(q*70.+5.),ns(q*70.+9.))-.5)*.35);}
 else if(id==5){em=vec3(1.,.16,.05)*aBlink*22.;al=vec3(.4,.05,.03);}
 else if(id==6){al=vec3(.05);ro=.8;}
 else if(id==7){em=vec3(.10,.75,.95)*(1.1+.5*step(.5,fract(q.x*60.)));al=vec3(.02);}
 else if(id==8){al=vec3(.46,.47,.49);ro=.45;al*=.88+.2*ns(q*10.);}
 else if(id==9){em=vec3(.75,.95,1.)*4.;}
 vec3 V=-rd;float nv=max(dot(n,V),.001);
 if(id==10){vec3 c=mix(lE,lH,.60)+vec3(0,0,.085);return dial((q-c).xy)*1.25;}
 float ao=0.,w=1.;for(int i=1;i<5;i++){float h=.035*float(i)*aS;ao+=(h-mapA(p+n*h).x)*w;w*=.65;}ao=clamp(1.-ao*3.2/aS,.12,1.);
 vec3 c=vec3(0);
 for(int i=0;i<2;i++){vec3 L=i==0?L1:L2,C=i==0?C1:C2;float nl=dot(n,L);float s=1.;
  if(i==0&&nl>0.){float t=.03*aS;for(int k=0;k<16;k++){float h=mapA(p+n*.01*aS+L*t).x;s=min(s,9.*h/t);t+=clamp(h,.02*aS,.18*aS);if(s<.01||t>2.2*aS)break;}s=clamp(s,0.,1.);}
  float wr=clamp((nl+.12)/1.12,0.,1.);vec3 H=normalize(L+V);float nh=max(dot(n,H),0.),sp=ggx(nh,max(ro*ro,.02))*(.04+.96*me)*max(nl,0.)*.35;
  c+=C*s*(al*(1.-me)*wr+sp*(me>.5?al*2.5:vec3(1)));}
 float fr=f0+(1.-f0)*pow(1.-nv,5.);
 vec3 hemi=mix(amb*.45,amb,.5+.5*dot(n,normalize(L2+vec3(0,.6,0))));c+=al*hemi*ao;c+=C1*.16*pow(1.-nv,3.)*(.35+.65*max(dot(n,L1),0.))*ao;
 c*=mix(.55,1.,ao);
 if(id==2||shell||id==3){vec3 r=reflect(rd,n);vec3 env=(mode&4)!=0?sky(cb*(r*vec3(1,1,-1)))+mix(vec3(.05,.18,.5),vec3(.35,.45,.55),ns(r*6.))*smoothstep(-.12,-.3,r.y)*.7+vec3(.1,.35,.9)*exp(-pow((r.y+.12)*16.,2.))*.8+vec3(6.)*smoothstep(.992,.998,dot(r,L1)):min(trace(cp,normalize(cb*(r*vec3(1,1,-1))),110),vec3(9.));
  if(id==2)c=vec3(.012,.008,.004)*(1.+C1)+env*vec3(1.,.74,.42)*(.9+.3*fr)+c*.05+C1*.0;else c+=env*(shell?fr*.8+.02:.22);}
 return c+em;}
// ---------- earth
float hi(ivec3 p){uvec3 q=uvec3(p+ivec3(4096))*uvec3(1597334673u,3812015801u,2798796415u);uint n=(q.x^q.y^q.z)*1597334673u;n^=n>>15;n*=2246822519u;n^=n>>13;return float(n>>8)/16777216.;}
float nb(vec3 x){vec3 fl0=floor(x),f=x-fl0;ivec3 i=ivec3(fl0);f=f*f*f*(f*(f*6.-15.)+10.);
 return mix(mix(mix(hi(i),hi(i+ivec3(1,0,0)),f.x),mix(hi(i+ivec3(0,1,0)),hi(i+ivec3(1,1,0)),f.x),f.y),mix(mix(hi(i+ivec3(0,0,1)),hi(i+ivec3(1,0,1)),f.x),mix(hi(i+ivec3(0,1,1)),hi(i+ivec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p,int o){float a=.5,s=0.;for(int i=0;i<o;i++){s+=a*nb(p);p=mat3(.0,1.6,1.2,-1.6,.72,-.96,-1.2,-.96,1.28)*p+3.1;a*=.52;}return s;}
vec3 earth(vec3 ro,vec3 rd,vec3 bg){vec3 c=eS.xyz;float b=dot(rd,c),D=b*b-dot(c,c)+eS.w*eS.w;float dm=sqrt(max(dot(c,c)-b*b,0.));vec3 pc=normalize(rd*b-c);float lit=clamp(dot(pc,eL)*.75+.45,0.,1.);
 vec3 at=vec3(.16,.46,1.);
 if(D<0.){float h=(dm-eS.w)/eS.w;return bg+at*(exp(-h*80.)*1.3+exp(-h*18.)*.20)*lit*lit;}
 float t=b-sqrt(D);vec3 n=normalize(rd*t-c);float ca=cos(eR),sa=sin(eR);vec3 q=vec3(ca*n.x+sa*n.z,n.y,-sa*n.x+ca*n.z);
 float l=max(dot(n,eL),0.);float ld=fb(q*2.1+vec3(1.7,4.2,.4),7);float land=smoothstep(.50,.525,ld);
 float dry=fb(q*4.+20.,5);vec3 g=mix(vec3(.022,.060,.018),vec3(.24,.16,.08),smoothstep(.40,.62,dry));g*=.6+.8*fb(q*26.,4);
 vec3 sea=mix(vec3(.003,.016,.060),vec3(.008,.070,.13),smoothstep(.43,.50,ld));vec3 H=normalize(eL-rd);float sp=pow(max(dot(n,H),0.),70.)*(1.-land);
 vec3 s=mix(sea,g,land);vec3 wq=q*3.2+vec3(fb(q*3.+eR*.4,4),fb(q*3.+5.,4),0.)*1.5;float cl=smoothstep(.50,.76,fb(wq+vec3(0,3,0),7));cl=max(cl,.40*smoothstep(.5,.8,fb(q*vec3(5,14,5)+wq,6)));
 vec3 col=s*l*2.6+sp*vec3(1.,.9,.7)*.7;col=mix(col,vec3(.93,.96,1.)*(l*.80+.01)*(.65+.5*fb(wq*3.,4)),cl*.92);float f=pow(1.-max(dot(n,-rd),0.),3.2);
 return col+at*(f*1.5+.035)*smoothstep(-.12,.5,dot(n,eL));}
void main(){
 vec2 uv=(gl_FragCoord.xy+J-.5*R)/R.y*2.;vec3 rc=normalize(vec3(uv-sh,fl)*vec3(1,1,1));vec3 rd=normalize(cb*rc);vec3 col;
 vec3 ra=normalize(vec3(uv,3.));   // astronaut camera: fixed lens, x right y up z forward
 ra.z=-ra.z; float hit=0.;vec3 fg=vec3(0);
 if((mode&2)!=0){vec3 ctr=aP;float rad=aS*(aK>0.?1.25+aK*6.:1.32);float b=dot(ra,ctr),D=b*b-dot(ctr,ctr)+rad*rad;
  if(D>0.){float t=max(b-sqrt(D),.01),te=b+sqrt(D);float px=.35/R.y*2./3.;for(int i=0;i<130;i++){vec3 p=ra*t;vec2 m=mapA(p);if(m.x<px*t){vec3 P=ra*t;float eg=0.;if(aCut<90.){vec3 q=(P-aP)*aM/aS;float w=1.-q.y+(ns(q*vec3(14.,5.,14.)+T*vec3(0,2.,0))-.5)*1.1;if(w>aCut){t+=.03;if(t>te)break;continue;}eg=smoothstep(aCut-.55,aCut,w);}fg=suit(P,ra,m,px*t)*aTint;
     if(aGlow>0.){vec3 q=(P-aP)*aM/aS;float w=1.-q.y;float g=smoothstep(1.7,5.5,w)*aGlow;float sr=ns(vec3(atan(q.x,q.z)*2.6,w*.8-T*2.,3.))*.7+ns(vec3(atan(q.x,q.z)*6.,w*2.-T*5.,9.))*.5;fg=mix(fg,vec3(1.,.42,.12)*(.25+2.2*sr*sr),clamp(g*1.2,0.,1.));}
     fg=mix(fg,vec3(1.,.50,.16)*3.2,eg*eg);hit=1.;break;}t+=m.x*.85;if(t>te)break;}}}
 if(hit>.5)col=fg;
 else{if((mode&1)!=0)col=trace(cp,rd,260);else col=sky(rd);
  if((mode&4)!=0)col=earth(vec3(0),vec3(uv,3.)/length(vec3(uv,3.))*vec3(1,1,-1),col);}
 O=vec4(min(col,vec3(40.)),1.);}
