#version 300 es
precision highp float;precision highp int;out vec4 O;
uniform vec2 R,J;uniform vec3 cp;uniform mat3 cb;uniform float fl,T;
uniform sampler2D BG,X1,X2;uniform vec3 eF,eW,eA,acc,acc2,C1,C2,pc;uniform vec4 m1,m2; // m: metal, scale, 0,0
uniform vec3 gP,hP,eL,eR,hL,hR,fL,fR,P1,P2;uniform mat3 gM,hM,M1,M2;uniform vec3 skin;uniform float skm,mo,brow,sq,lens,ear,pmet,gon;uniform int pt;uniform vec4 pr[12];uniform vec4 pq[12];
float ell(vec3 p,vec3 r){float a=length(p/r),b=length(p/(r*r));return a*(a-1.)/max(b,1e-4);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float cap(vec3 p,vec3 a,vec3 b,float r,float s){vec3 q=p-a,d=b-a;float h=clamp(dot(q,d)/dot(d,d),0.,1.);return length(q-d*h)-mix(r,s,h);}
float rb(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float rb2(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
mat2 ro(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float heart(vec2 p){p.x=abs(p.x);p.y+=.55;if(p.y+p.x>1.)return sqrt(dot(p-vec2(.25,.75),p-vec2(.25,.75)))-.3535;return sqrt(min(dot(p-vec2(0,1),p-vec2(0,1)),dot(p-.5*max(p.x+p.y,0.),p-.5*max(p.x+p.y,0.))))*sign(p.x-p.y);}
float star(vec2 p,float r,float rf){const vec2 k1=vec2(.809016994,-.587785252),k2=vec2(-.809016994,-.587785252);p.x=abs(p.x);p-=2.*max(dot(k1,p),0.)*k1;p-=2.*max(dot(k2,p),0.)*k2;p.x=abs(p.x);p.y-=r;vec2 ba=rf*vec2(.587785252,.809016994)-vec2(0,1);float h=clamp(dot(p,ba)/dot(ba,ba),0.,r);return length(p-ba*h)*sign(p.y*ba.x-p.x*ba.y);}
float ext(float d,float z,float h,float r){vec2 w=vec2(d+r,abs(z)-h+r);return min(max(w.x,w.y),0.)+length(max(w,0.))-r;}
float M;vec3 L;
void u(inout float d,float e,float m){if(e<d){d=e;M=m;}}
float goat(vec3 w){
 vec3 p=gM*(w-gP);p.y/=sq;p.xz*=mix(1.,sq,.5);
 float b=length(p-vec3(0,1.25,0))-1.5;if(b>.3)return b;
 float d=1e3;
 // body and vest
 vec3 q=p;float vy=clamp((q.y-.56)/.42,0.,1.);float bd=cap(q,vec3(0,.56,0),vec3(0,.96,-.01),.33,.235);
 float open=smoothstep(.05,.075,abs(q.x)-.02*(q.y-.5))+step(q.z,0.);open=min(open,1.);
 float puf=.038*sqrt(abs(sin((q.y-.37)*3.14159/.165)));float vest=max(bd-.035*open-puf*open,max(.36-q.y,q.y-1.13));
 u(d,smin(bd,ell(q-vec3(0,.44,0),vec3(.31,.2,.27)),.08),1.);u(d,vest*.8,open>.5?5.:1.);
 u(d,cap(q,vec3(0,1.0,0),vec3(0,1.3,.04),.2,.2),1.);
 u(d,ell(q-vec3(0,.56,-.42),vec3(.09,.13,.1)),1.);
 // arms, legs
 float arm=smin(cap(q,vec3(-.3,.98,0),eL,.1,.082),cap(q,eL,hL,.082,.075),.03);u(d,arm,1.);arm=smin(cap(q,vec3(.3,.98,0),eR,.1,.082),cap(q,eR,hR,.082,.075),.03);u(d,arm,1.);
 u(d,length(q-hL-normalize(hL-eL)*.05)-.105,10.);u(d,length(q-hR-normalize(hR-eR)*.05)-.105,10.);
 for(int i=0;i<2;i++){vec3 f=i==0?fL:fR;float s=i==0?-1.:1.;u(d,cap(q,vec3(.15*s,.42,0),f+vec3(0,.14,0),.115,.095),1.);vec3 o=q-f-vec3(0.015*s,.085,.07);o.y+=.05*smoothstep(0.,.2,o.z)*step(0.,o.y);float sh=rb(o,vec3(.118,.085,.205),.075);u(d,sh,o.y<-.03?7.:6.);u(d,max(abs(length((q-f-vec3(0,.19,0)).xz)-.105)-.02,abs(q.y-f.y-.19)-.03)-.012,5.);}
 // chain
 q=p-vec3(0,1.035,.045);q.yz=ro(-.62)*q.yz;float an=atan(q.x,q.z);float ch=length(vec2(length(q.xz*vec2(1.,.84))-.262,q.y))-.021-.006*sin(an*44.);u(d,ch*.8,12.);
 q=p-vec3(0,.79,.415);q.yz=ro(-.12)*q.yz;float md=ext(length(q.xy)-.125,q.z,.03,.012);md=min(md,ext(star(q.xy,.095,.5),q.z-.03,.014,.006));u(d,md,12.);
 // head
 vec3 h=hM*(p-hP);float hb=length(h-vec3(0,.15,0))-1.02;if(hb>.25){return min(d,hb);}
 vec3 s=vec3(abs(h.x),h.yz);
 float hd=ell(h,vec3(.42,.40,.40));hd=smin(hd,ell(h-vec3(0,-.15,.33),vec3(.235,.185,.29)),.16);hd=smin(hd,ell(s-vec3(.1,-.13,.5),vec3(.1,.085,.11)),.07);
 vec3 bq=h-vec3(0,-.44,.40);float bt=mix(1.2,.25,clamp((-bq.y+.14)/.36,0.,1.));hd=smin(hd,ell(bq,vec3(.10*bt+.012,.21,.085*bt+.012))*.7,.05);
 hd=max(hd,-ell(s-vec3(.085,-.10,.605),vec3(.03,.02,.03)));
 float ml=abs(h.y+.245-1.5*h.x*h.x);if(mo>.04){float mc=ell(h-vec3(0,-.25-.035*mo-.0,.56),vec3(.075+.035*mo,.012+.062*mo,.20));if(-mc>hd-.004)ml=mc<.006?0.:ml;hd=max(hd,-mc);}float hm=(ml<.011&&h.z>.3&&s.x<.15)?11.:1.;u(d,hd,hm);
 if(mo>.15)u(d,ell(h-vec3(0,-.285-.055*mo,.47),vec3(.062,.022,.11)),9.);u(d,cap(s,vec3(.10,.205+.055*brow,.43-.02*brow),vec3(.27,.195+.075*brow,.345-.02*brow),.026,.017),10.);
 for(int i=0;i<3;i++){float a=float(i)-1.;u(d,smin(length(h-vec3(a*.1,.40-abs(a)*.03,.13+.05*abs(a)))-.085,hd,.05),1.);}
 vec3 e=s-vec3(.37,.05,-.04);e.xy=ro(ear)*e.xy;e.yz=ro(-.5)*e.yz;e.x-=.2;float ed=ell(e,vec3(.25,.11,.05));float ei=ell(e-vec3(.0,0,.035),vec3(.19,.07,.03));u(d,ed*.8,1.);u(d,ei*.8,9.);
 vec3 n=s-vec3(.165,.30,.02);n.xy=ro(.22)*n.xy;const float RR=.43;vec2 v=vec2(n.y,n.z+RR);float a=atan(v.x,v.y);if(a<-1.4)a+=6.2832;a=clamp(a,0.,2.5);n.x-=.05*a*a;float hr=mix(.112,.025,a/2.5);float hn=length(vec3(n.x,v-RR*vec2(sin(a),cos(a))))-hr-.010*sin(a*24.);u(d,hn*.72,2.);
 // glasses
 vec3 g=s-vec3(.185,.045,.415);g.xz=ro(-.30)*g.xz;float g2=lens<.5?rb2(g.xy,vec2(.172,.112),.055):heart(g.xy/.33-vec2(0,-.02))*.33;
 u(d,ext(g2,g.z,.018,.006),3.);u(d,ext(abs(g2)-.02,g.z,.034,.014),4.);u(d,cap(s,vec3(0,.075,.47),vec3(.06,.075,.46),.022,.022),4.);u(d,cap(s,vec3(.345,.07,.355),vec3(.43,.07,-.02),.02,.02),4.);
 return d*min(1.,sq);}
float txt(sampler2D X,vec3 w,vec3 P,mat3 Q,float S){vec3 q=Q*(w-P)/S;vec2 b=vec2(1.,.3125);vec2 o=max(abs(q.xy)-b,0.);float bx=length(vec3(o,max(abs(q.z)-.1,0.)));if(bx>.08)return bx*S;vec2 c=clamp(q.xy,-b*.995,b*.995);float d=textureLod(X,vec2(.5+.5*c.x,.5-.5*c.y/b.y),0.).r+length(o);float k=clamp(1.+d/.062,0.,1.);float hz=.045+.062*sqrt(max(1.-k*k,0.));vec2 w2=vec2(d,(abs(q.z)-hz)*.72);return (min(max(w2.x,w2.y),0.)+length(max(w2,0.))-.002)*S*.8;}
float prop(vec3 w,int i){vec4 a=pr[i];vec3 q=w-a.xyz;float b=length(q)-a.w*.62;if(b>.12)return b;q.xz=ro(pq[i].y)*q.xz;q.yz=ro(pq[i].x)*q.yz;q.xy=ro(pq[i].z)*q.xy;q/=a.w;float d;
 if(pt==0){float r=length(q.xy);d=ext(r-.5,q.z,.07,.03);d=max(d,-ext(r-.40,abs(q.z)-.07,.02,.005));d=min(d,ext(star(q.xy,.27,.5),q.z,.072,.01));}
 else if(pt==1)d=ext(heart(q.xy*1.05)*.95,q.z,.19,.17);
 else if(pt==2)d=ext(star(q.xy,.44,.52)-.05,q.z,.15,.12);
 else if(pt==3)d=length(q)-.45;
 else d=rb(q,vec3(.5,.16,.16),.08);
 return d*a.w*.9;}
float map(vec3 w){float d=1e3;if(gon>.5)d=goat(w);if(m1.y>0.)u(d,txt(X1,w,P1,M1,m1.y),8.);if(m2.y>0.)u(d,txt(X2,w,P2,M2,m2.y),13.);for(int i=0;i<12;i++)if(pr[i].w>.01)u(d,prop(w,i),14.);return d;}
vec3 env(vec3 d,float ro,float nu){vec3 c=mix(mix(eF,eW,smoothstep(-.35,.45,d.y))*.62,mix(vec3(.50,.36,.24),vec3(1.0,.93,.84),smoothstep(-.35,.45,d.y)),nu);c*=mix(.16,1.,smoothstep(.02,.30+ro*.2,abs(d.y+.06)));float a=atan(d.x,d.z),s=.05+ro*.35;
 c+=vec3(2.5)*smoothstep(.72-s,.72+s,d.y);c+=vec3(3.1)*smoothstep(.17+s,.17-s*.5,abs(a+.95))*smoothstep(.62+s,.62-s,abs(d.y-.12));c+=eA*2.1*smoothstep(.12+s,.12-s*.5,abs(a-1.25))*smoothstep(.7+s,.7-s,abs(d.y-.05));c+=eA*.9*smoothstep(.3+s,.3-s,abs(abs(a)-2.7))*smoothstep(.5,.2,abs(d.y));return c;}
const vec3 KL=vec3(-.42,.78,.46);
float shd(vec3 p,vec3 l,float mx){float r=1.,t=.05;for(int i=0;i<18;i++){float h=map(p+l*t);r=min(r,7.*h/t);t+=clamp(h,.05,.3);if(r<.02||t>mx)break;}r=clamp(r,0.,1.);return r*r*(3.-2.*r);}
vec3 lin(vec3 c){return pow(c,vec3(2.2));}
void main(){vec2 f=gl_FragCoord.xy+J;vec2 p=(f-.5*R)/R.y*2.;vec3 rd=normalize(cb*vec3(p,-fl));vec3 ro=cp;
 vec3 bg=lin(textureLod(BG,vec2(f.x/R.x,1.-f.y/R.y),0.).rgb);vec3 kl=normalize(KL);
 float t=max(0.,(cp.z-2.3)/max(.2,-rd.z));float d,m=0.;bool hit=false;for(int i=0;i<90;i++){vec3 q=ro+rd*t;d=map(q);if(d<.0012*t*.3){hit=true;m=M;break;}t+=d*.92;if(t>cp.z+6.)break;if(q.y<-.0&&rd.y<0.)break;}
 float tf=rd.y<-.001?-ro.y/rd.y:1e3;vec3 c;
 if(hit&&t<tf){vec3 q=ro+rd*t;vec2 e=vec2(.0016,-.0016);vec3 n=normalize(e.xyy*map(q+e.xyy)+e.yyx*map(q+e.yyx)+e.yxy*map(q+e.yxy)+e.xxx*map(q+e.xxx));
  float ao=1.;for(int i=1;i<4;i++){float h=.07*float(i);ao-=(h-map(q+n*h))*1.5/float(i);}ao=clamp(ao,.25,1.);float nl=dot(n,kl);float sh=nl>0.?shd(q+n*.01,kl,1.6):0.;
  vec3 r=reflect(rd,n);float fr=pow(1.-max(dot(n,-rd),0.),5.);vec3 al;float met=0.,rg=.25,sp=.05;
  if(m<1.5){if(skin.r+skin.g+skin.b>0.){al=skin;met=skm;}else{al=vec3(1.,.70,.17)*1.18;met=1.;}rg=.07;}else if(m<2.5){al=vec3(.95,.90,.86);met=1.;rg=.10;}else if(m<3.5){vec3 hw=q-gP-hP;n=normalize(n+vec3(hw.x*1.1,(hw.y-.05)*2.2,0.));r=reflect(rd,n);vec3 ir=.5+.5*cos(6.2832*(vec3(.02,.36,.62)+hw.x*.9+hw.y*1.3+T*.12));c=vec3(.006)+ir*ir*(.20+.25*smoothstep(-.1,.16,hw.y))+env(r,.02,.5)*.30;c=c*ao;O=vec4(c/(1.+max(c.r,max(c.g,c.b))*.22),1.);return;}
  else if(m<4.5){al=vec3(.015);sp=.06;rg=.06;}else if(m<5.5){al=acc;sp=.07;rg=.1;}else if(m<6.5){al=vec3(.92);}else if(m<7.5){al=acc2;}else if(m<8.5){al=C1;met=m1.x;rg=.07;}else if(m<9.5){al=vec3(.95,.25,.32);}else if(m<10.5){al=vec3(.035,.02,.015);sp=.08;rg=.1;}else if(m<11.5){al=vec3(.10,.03,.01);}else if(m<12.5){al=vec3(.93,.95,1.);met=1.;rg=.04;}else if(m<13.5){al=C2;met=m2.x;rg=.07;}else{al=pc;met=pmet;rg=.08;}
  vec3 di=al*(vec3(1.9)*max(nl,0.)*sh+mix(eF,eW,.5+.5*n.y)*.38+vec3(.34)*(.6+.4*n.y)+eA*.25*max(dot(n,normalize(vec3(.8,.1,-.3))),0.))*ao;
  vec3 me=env(r,rg,.72)*mix(al,vec3(1),fr)*mix(.55,1.,ao)*mix(.72,1.,sh)+al*.10*(.5+max(nl,0.)*sh);
  c=mix(di+env(r,rg,.15)*(sp+(1.-sp)*fr)*.8*ao,me,met);c=c/(1.+max(c.r,max(c.g,c.b))*.20);}
 else{c=bg;if(tf<cp.z+5.){vec3 q=ro+rd*tf;float k=smoothstep(3.2,1.4,length(q.xz*vec2(.8,1.)));if(k>0.){float s=shd(q+vec3(0,.012,0),kl,2.8);float o=clamp(map(q+vec3(0,.16,0))/.16,0.,1.);o=mix(1.,o,.55);c*=mix(1.,(.42+.58*s)*o,k);}}}
 O=vec4(c,1.);}
