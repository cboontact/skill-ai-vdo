#version 300 es
precision highp float;out vec4 O;uniform sampler2D S;uniform vec2 R;uniform float N,exp0,blm,win,fade,T;
vec3 bl(vec2 u,float l){vec2 s=exp2(l)/R;vec3 c=vec3(0);float w=0.;for(int i=-2;i<3;i++)for(int j=-2;j<3;j++){float g=exp(-float(i*i+j*j)*.42);c+=textureLod(S,u+vec2(i,j)*s*.8,l).rgb*g;w+=g;}return c/w;}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
float rr(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec2 u=gl_FragCoord.xy/R;vec3 c=textureLod(S,u,0.).rgb/N;vec3 b=bl(u,2.)*.30+bl(u,3.)*.22+bl(u,4.)*.14+bl(u,5.)*.08+bl(u,6.)*.035+bl(u,7.)*.015;b/=N;
 vec2 st=vec2(0);vec3 an=vec3(0);float w=0.;for(int i=-14;i<15;i++){float g=exp(-float(i*i)*.020);an+=textureLod(S,u+vec2(float(i)*.014,0.),4.).rgb*g;w+=g;}an/=w*N;
 c=c+b*blm+an*vec3(.35,.6,1.)*.05*blm;
 if(win>0.){vec2 p=(gl_FragCoord.xy-.5*R)/R.y*2.;float d=rr(p-vec2(0,.04),vec2(.515,.90),.24);float lm=.5+.5*p.y;
  vec3 m=vec3(.020,.024,.030)*(1.+.25*h(floor(gl_FragCoord.xy*.5)));m+=vec3(.05,.032,.02)*smoothstep(.12,.0,d);
  float g1=smoothstep(.012,.0,abs(d-.012));m+=vec3(.30,.17,.09)*g1*(.35+lm*.6);m*=1.-.8*smoothstep(.006,.0,abs(d-.034));
  c=mix(c,m+b*.35,smoothstep(-.001,.002,d)*win);c*=1.-.45*win*smoothstep(-.10,.0,d)*step(d,0.);
  float gl=smoothstep(.10,.0,abs(p.x*.8+p.y*.6-.62))*.012+smoothstep(.03,.0,abs(p.x*.8+p.y*.6-.42))*.010;c+=gl*win*step(d,0.)*vec3(.6,.8,1.);}
 c=aces(c*exp0*.82)*fade;O=vec4(pow(c,vec3(1./2.2)),1.);}
