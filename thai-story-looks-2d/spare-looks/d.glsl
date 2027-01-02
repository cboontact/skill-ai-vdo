#version 300 es
precision highp float;out vec4 O;uniform vec2 R,J;uniform vec3 cp,ct;uniform float fl,sw,bt;
float M;vec3 L;
float ell(vec3 p,vec3 r){float a=length(p/r),b=length(p/(r*r));return a*(a-1.)/max(b,1e-4);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
float cap(vec3 p,vec3 a,vec3 b,float r,float s){vec3 q=p-a,d=b-a;float h=clamp(dot(q,d)/dot(d,d),0.,1.);return length(q-d*h)-mix(r,s,h);}
float rb(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float tor(vec3 p,float a,float b){return length(vec2(length(p.xz)-a,p.y))-b;}
float cone(vec3 p,float y0,float y1,float r0,float r1){float h=clamp((p.y-y0)/(y1-y0),0.,1.);float d=(length(p.xz*vec2(1.,1.12))-mix(r0,r1,h))*.9;return smax(d,max(y0-p.y,p.y-y1),.06);}
mat2 ro(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float hs(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}
void u(inout float d,float e,float m,vec3 l){if(e<d){d=e;M=m;L=l;}}
void limb(inout float d,vec3 p,vec3 a,vec3 b,vec3 c,float r,float m,float mh){float e=smin(cap(p,a,b,r,r*.9),cap(p,b,c,r*.9,r*.86),.04);u(d,e,m,p);u(d,length(p-c-normalize(c-b)*.06)-r*1.2,mh,p);vec3 q=p-mix(b,c,.55);}
float cape(vec3 p,float w0,float w1,float y1){p.z+=.05;float h=clamp(p.y/y1,0.,1.);float a=atan(p.x,p.z);float r=mix(w0,w1,pow(h,.7))+.035*(1.-h)*sin(a*9.);float d=abs(length(p.xz)-r)-.03;return smax(smax(d*.7,p.z-.03-.05*h,.05),max(.05-p.y,p.y-y1),.05);}
float doom(vec3 w){vec3 p=w-vec3(-.55*bt,0,0);p.xz=ro(.95*bt)*p.xz;vec3 w0=p;p.y/=1.28;float b=length(p-vec3(0,1.1,0))-1.75;if(b>.3)return b;float d=1e3;vec3 s=vec3(abs(p.x),p.yz);
 u(d,cone(p,.34,1.16,.46,.25)-.02,1.,p);u(d,max(tor(p-vec3(0,.66,0),.375,.055),-1.),3.,p);u(d,rb(p-vec3(0,.66,.37),vec3(.09,.085,.04),.02),3.,p);
 u(d,cap(s,vec3(.17,.42,.02),vec3(.19,.16,.04),.135,.12),2.,p);u(d,rb(s-vec3(.2,.09,.11),vec3(.135,.10,.215),.085),2.,p);
 limb(d,p,vec3(-.36,1.0,0),vec3(-.60,.80,.10),vec3(-.50,.62,.36),.115,2.,2.);
 limb(d,p,vec3(.36,1.0,0),mix(vec3(.66,.92,.20),vec3(.44,1.0,.36),bt),mix(vec3(.74,1.14,.42),vec3(.30,1.04,.78),bt),.115,2.,2.);
 u(d,length(s-vec3(.35,1.03,.0))-.17,2.,p);
 u(d,cape(p,.86,.40,1.2),4.,p);u(d,ell(s-vec3(.235,1.10,.20),vec3(.095,.095,.06)),3.,p);u(d,ell(p-vec3(0,1.10,-.04),vec3(.42,.17,.32)),4.,p);
 float db=d,mb=M;vec3 lb=L;d=1e3;vec3 h=(w0-vec3(0,1.80,.03))/.66;h.yz=ro(.05)*h.yz;vec3 hs_=vec3(abs(h.x),h.yz);
 float hd=ell(h-vec3(0,.03,-.05),vec3(.55,.56,.52));hd=smin(hd,ell(h-vec3(0,.42,-.16),vec3(.22,.26,.26)),.2);float op=ell(h-vec3(0,-.05,.46),vec3(.385,.47,.42));hd=smax(hd,-op,.05);u(d,hd,4.,h);
 float mk=ell(h-vec3(0,-.02,.03),vec3(.405,.45,.42));mk=smin(mk,rb(h-vec3(0,-.30,.26),vec3(.17,.10,.13),.07),.10);
 mk=smin(mk,cap(hs_,vec3(.05,.10,.43),vec3(.25,.17,.34),.035,.028),.04);mk=smin(mk,cap(h,vec3(0,.08,.43),vec3(0,-.08,.49),.03,.048),.05);
 mk=smax(mk,-ell(hs_-vec3(.155,.045,.43),vec3(.095,.055,.10)),.02);mk=max(mk,-rb(h-vec3(0,-.235,.44),vec3(.125,.034,.10),.015));
 u(d,mk,5.,h);u(d,length(hs_-vec3(.30,-.10,.285))-.026,2.,h);u(d,length(hs_-vec3(.27,-.24,.27))-.026,2.,h);u(d,length(hs_-vec3(.17,.29,.335))-.026,2.,h);u(d,ell(h-vec3(0,0,.08),vec3(.34,.36,.30)),6.,h);d*=.66;if(db<d){d=db;M=mb;L=lb;}return d;}
float stra(vec3 w){vec3 p=w-mix(vec3(.98,0.,.75),vec3(1.22,.30,.15),bt);p.xz=ro(mix(-.30,-1.0,bt))*p.xz;p/=.84;vec3 w0=p;p.y/=1.28;float b=length(p-vec3(0,1.1,0))-1.6;if(b>.3)return b*.84;float d=1e3;vec3 s=vec3(abs(p.x),p.yz);
 u(d,cone(p,.34,1.14,.42,.22)-.02,7.,p);u(d,tor(p-vec3(0,.68,0),.34,.05),8.,p);u(d,length(p-vec3(0,1.0,.27))-.085,9.,p);u(d,abs(length((p-vec3(0,1.0,.28)).xy)-.10)+max(abs(p.z-.28)-.03,0.)-.02,3.,p);
 u(d,cap(s,vec3(.15,.42,.02),vec3(.17,.16,.04),.12,.11),10.,p);u(d,rb(s-vec3(.18,.09,.10),vec3(.12,.10,.20),.08),8.,p);
 limb(d,p,vec3(-.32,1.0,0),vec3(-.52,.84,.22),mix(vec3(-.42,1.04,.48),vec3(-.28,1.02,.74),bt),.10,7.,11.);limb(d,p,vec3(.32,1.0,0),vec3(.54,.80,.16),mix(vec3(.48,.96,.46),vec3(.30,1.0,.72),bt),.10,7.,11.);
 u(d,cape(p,.74,.36,1.12),12.,p);{vec3 q=p-vec3(0,1.28,0);float a=atan(q.x,q.z);float r=.36+.45*(q.y+.1);float cl=smax(abs(length(q.xz)-r)-.028,max(-.16-q.y,q.y-.36+.25*step(0.,q.z)*q.z),.03);cl=smax(cl,.25-abs(a)*.28+q.y*.0-.0,.02);cl=max(cl,-(abs(a)-1.15)*.3);u(d,cl*.75,12.,q);}
 float db=d,mb=M;vec3 lb=L;d=1e3;vec3 h=(w0-vec3(0,1.76,.02))/.64;h.yz=ro(-.10)*h.yz;vec3 k=vec3(abs(h.x),h.yz);
 float hd=ell(h,vec3(.42,.43,.41));hd=smin(hd,ell(h-vec3(0,-.25,.10),vec3(.24,.20,.26)),.12);u(d,smin(hd,length(h-vec3(0,-.07,.43))-.045,.04),13.,h);u(d,ell(k-vec3(.42,-.04,0.),vec3(.06,.10,.07)),13.,h);
 float hr=ell(h-vec3(0,.07,-.05),vec3(.475,.47,.455));hr=smax(hr,-ell(h-vec3(0,-.19,.45),vec3(.375,.42,.46)),.04);hr=smin(hr,ell(h-vec3(.10,.37,.20),vec3(.30,.14,.20)),.08);u(d,hr,14.,h);
 u(d,cap(k,vec3(.09,.10,.395),vec3(.24,.155,.335),.026,.018),15.,h);u(d,cap(k,vec3(.012,-.19,.42),vec3(.10,-.215,.375),.022,.014),15.,h);u(d,ell(h-vec3(0,-.38,.27),vec3(.085,.10,.09)),15.,h);
 d*=.64;if(db<d){d=db;M=mb;L=lb;}return d*.84;}

#define PC mix(vec3(.80,1.86,.50),vec3(.42,1.42,.42),bt)

float half_(vec3 p,float m){p.xz=ro(.12)*p.xz;float n=.14*sin(p.y*5.+m*3.)+.09*sin(p.z*8.+p.y*3.);float e=length(p)-1.;return smax(e,m*(p.x+n)+.10,.03);}
float map(vec3 w){w+=.006*sin(w.yzx*23.+2.*sin(w.zxy*11.));float d=doom(w);float m0=M;vec3 l0=L;float d2=stra(w);if(d2<d)d=d2;else{M=m0;L=l0;}vec3 q=w-PC;u(d,(length(q)-mix(.34,.17+.10*pow(abs(sin(atan(q.y,q.x)*4.)),.7),bt))*mix(1.,.6,bt),20.,q);
 u(d,smax(length(w.xz*vec2(1.,1.05)-vec2(.28,.1))-1.95-.05*sin(atan(w.x,w.z)*14.),abs(w.y+.16)-.155,.05),21.,w);u(d,smax(length(w.xz-vec2(0,-.05))-1.02,abs(w.y+.0)-.0,.01),21.,w);
 vec3 c=w-vec3(-.55,5.75,-7.);if(length(c)<3.2){c/=1.35;c.xy=ro(.5)*c.xy;u(d,half_(c-vec3(.30,.06,0),-1.)*1.2,22.,c-vec3(.30,.06,0));u(d,half_(c+vec3(.30,.06,0),1.)*1.2,22.,c+vec3(.30,.06,0));}else u(d,length(c)-2.9,0.,c);
 return d;}
vec3 cell(vec3 p,out float e,out float id){vec3 g=floor(p),f=fract(p);float a=9.,b=9.;id=0.;for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)for(int k=-1;k<2;k++){vec3 o=vec3(i,j,k);vec3 r=o+vec3(hs(g+o),hs(g+o+7.),hs(g+o+13.))-f;float t=dot(r,r);if(t<a){b=a;a=t;id=hs(g+o+3.);}else if(t<b)b=t;}e=sqrt(b)-sqrt(a);return .5+.5*cos(6.28*(id+vec3(0.,.33,.67)));}
vec3 env(vec3 d,float r){vec3 c=mix(vec3(.05,.10,.06),vec3(.30,.20,.50),smoothstep(-.5,.6,d.y));float a=atan(d.x,d.z),s=.05+r*.35;c+=vec3(2.6,2.5,2.3)*smoothstep(.68-s,.68+s,d.y);c+=vec3(2.6)*smoothstep(.2+s,.2-s*.5,abs(a+.95))*smoothstep(.62+s,.62-s,abs(d.y-.12));c+=vec3(.5,2.6,1.)*smoothstep(.2+s,.2-s*.5,abs(a-1.35))*smoothstep(.7+s,.7-s,abs(d.y));return c;}
vec3 sky(vec2 p){vec3 c=mix(mix(vec3(.50,.20,.30),vec3(.95,.45,.18),bt),mix(vec3(.05,.10,.30),vec3(.25,.03,.10),bt),smoothstep(-.5,.75,p.y));float b=sin(p.x*7.)*.05+sin(p.x*3.+1.)*.09;float y=p.y+.22+b;c=mix(c,mix(vec3(.10,.10,.28),vec3(.30,.05,.12),bt),smoothstep(.006,-.006,y));c*=1.-.35*smoothstep(.0,.05,y)*smoothstep(.10,.03,y);vec2 g=floor(p*6.);vec2 f=fract(p*6.)-.5;float h=hs(vec3(g,1.));f-=.25*vec2(sin(h*40.),cos(h*70.));float st=length(f)*(1.+.45*cos(atan(f.y,f.x)*5.));c=mix(c,vec3(1.,.80,.30),smoothstep(.14,.12,st)*step(.55,h)*step(.1,p.y));return c*(.94+.12*hs(vec3(floor(p*240.),2.)));}
float shd(vec3 p,vec3 l){float r=1.,t=.04;for(int i=0;i<30;i++){float h=map(p+l*t);r=min(r,8.*h/t);t+=clamp(h,.03,.25);if(r<.02||t>3.5)break;}r=clamp(r,0.,1.);return r*r*(3.-2.*r);}
void main(){vec2 p=(gl_FragCoord.xy+J-.5*R)/R.y*2.;vec3 w=normalize(ct-cp),x=normalize(cross(w,vec3(0,1,0))),y=cross(x,w),rd=normalize(x*p.x+y*p.y+w*fl),q;float t=2.,d;bool hit=false;
 for(int i=0;i<170;i++){q=cp+rd*t;d=map(q);if(d<.0008*t){hit=true;break;}t+=d*.8;if(t>20.)break;}
 vec3 c=sky(p),kl=normalize(vec3(-.5,.8,.62));if(hit){float m=M;vec3 l=L;if(m<.5){O=vec4(c,1.);return;}vec2 e=vec2(.0012,-.0012);vec3 n=normalize(e.xyy*map(q+e.xyy)+e.yyx*map(q+e.yyx)+e.yxy*map(q+e.yxy)+e.xxx*map(q+e.xxx));
  float ao=1.;for(int i=1;i<5;i++){float h=.06*float(i);ao-=(h-map(q+n*h))*1.1/float(i);}ao=clamp(ao,.2,1.);float nl=max(dot(n,kl),0.),sh=nl>0.?shd(q+n*.01,kl):0.;vec3 al=vec3(.5),em=vec3(0);float met=0.,rg=.3,sp=.05;
  if(m==1.){al=vec3(.03,.30,.10);if(abs(l.x)<.012)al*=.5;}else if(m==2.){al=vec3(.62,.66,.74);met=1.;rg=.15;}else if(m==3.){al=vec3(1.,.66,.16);met=1.;rg=.1;}else if(m==4.){al=vec3(.025,.36,.11);rg=.5;}
  else if(m==5.){al=vec3(.66,.69,.76);met=1.;rg=.16;if(abs(l.y+.235)<.05&&abs(l.x)<.14&&l.z>.3){al=vec3(.03);if(abs(fract(l.x*14.)-.5)<.16)al=vec3(.5);}}
  else if(m==6.){al=vec3(.01);vec2 k=vec2(abs(l.x)-.145,l.y-.04);if(length(k*vec2(1.,1.4))<.055)em=vec3(.25,2.6,.7);}
  else if(m==7.){al=vec3(.03,.10,.42);if(abs(l.x)<.02)al=vec3(.02,.04,.2);}else if(m==8.)al=vec3(.35,.15,.05);else if(m==9.){al=vec3(.1,.8,.3);em=vec3(.1,1.4,.4);}else if(m==10.)al=vec3(.03,.04,.10);else if(m==11.)al=vec3(.95,.62,.08);
  else if(m==12.)al=vec3(.72,.02,.04);else if(m==13.){al=vec3(.95,.60,.42);vec2 k=vec2(abs(l.x)-.155,l.y-.015);if(l.z>.2){float r=length(k*vec2(1.,.82));if(r<.072)al=vec3(1.);if(length((k-vec2(-.01*sign(l.x),.008))*vec2(1.,.85))<.052)al=vec3(.03,.12,.30);if(length(k-vec2(0,.008))<.026)al=vec3(.005);if(length(k-vec2(-.018*sign(l.x),.035))<.015)em=vec3(1.4);}}
  else if(m==14.){al=vec3(.035,.02,.02);if(abs(l.x)>.40&&l.y<.10&&l.y>-.2)al=vec3(.30,.30,.33);sp=.08;}else if(m==15.)al=vec3(.03,.018,.015);
  else if(m==20.){float a,i;vec3 v=cell(n*2.3+4.,a,i);al=mix(mix(vec3(.05,.25,.65),vec3(.12,.5,.15),step(.35,i)),mix(vec3(.75,.42,.12),vec3(.5,.10,.35),step(.8,i)),step(.6,i));float s=smoothstep(.09,.03,a);em=vec3(.35,2.8,.9)*s;al*=1.-s;}
  else if(m==21.){float a,i;cell(vec3(q.x,0.,q.z)*2.2,a,i);al=mix(vec3(.10,.11,.14),vec3(.20,.21,.26),i);al*=smoothstep(.0,.07,a)*.8+.2;if(n.y<.6)al*=.7;rg=.4;}
  else if(m==22.){float r=length(l);if(r<.985){em=vec3(3.,.75,.12)*smoothstep(.2,1.,1.15-r)+vec3(.35,.05,.02);al=vec3(.2,.06,.03);}else{al=mix(vec3(.04,.16,.5),vec3(.10,.38,.12),step(.1,sin(l.x*5.+sin(l.y*4.))*sin(l.y*5.+l.z*3.)));}}
  met=0.;rg=.9;sp=.02;if(m==2.)al=vec3(.40,.44,.52);if(m==5.&&max(al.r,al.b)>.52)al=vec3(.52,.56,.64);if(m==3.)al=vec3(.85,.50,.06);if(m==20.&&bt>.5){al=vec3(1.,.7,.1);em=vec3(1.5,.9,.15);}n=normalize(n+.13*sin(q.zxy*31.+3.*sin(q.yzx*17.))+.05*sin(q.yzx*90.+4.*sin(q*41.)));nl=max(dot(n,kl),0.);vec3 r=reflect(rd,n);float fr=pow(1.-max(dot(n,-rd),0.),5.);vec3 gl=vec3(.25,1.9,.65)*.5*max(dot(n,normalize(PC-q)),0.)/(1.+3.*dot(PC-q,PC-q));
  vec3 di=al*(vec3(2.5,2.3,2.05)*nl*sh+mix(vec3(.12,.30,.18),vec3(.55,.45,.85),.5+.5*n.y)*.75*ao+gl*2.+vec3(.3,1.,.5)*.55*pow(max(dot(n,normalize(vec3(.9,.25,-.5))),0.),1.5));
  c=mix(di+env(r,rg)*(sp+(1.-sp)*fr)*.55*ao,env(r,rg)*mix(al,vec3(1),fr)*mix(.4,1.,ao)*mix(.7,1.,sh)+al*(.12+.3*nl*sh)+gl,met)+em;if(m==22.)c=mix(c,sky(p),.12);}
 // glow of the planet and the spell rings
 float ta=dot(PC-cp,rd);float g=length(cp+rd*ta-PC);if(ta<t+.4)c+=mix(vec3(.12,.9,.32)*.018,vec3(1.,.55,.15)*.03,bt)/(g*g+.05);
 O=vec4(c,1.);}
