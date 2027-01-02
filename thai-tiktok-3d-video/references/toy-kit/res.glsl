#version 300 es
precision highp float;out vec4 O;uniform sampler2D S;uniform vec2 R;uniform float N,blm;
vec3 bl(vec2 u,float l){vec2 s=exp2(l)/R;vec3 c=vec3(0);float w=0.;for(int i=-2;i<3;i++)for(int j=-2;j<3;j++){float g=exp(-float(i*i+j*j)*.42);vec3 q=textureLod(S,u+vec2(i,j)*s*.8,l).rgb/N;c+=max(q-.95,0.)*g;w+=g;}return c/w;}
void main(){vec2 u=gl_FragCoord.xy/R;vec3 c=textureLod(S,u,0.).rgb/N;c+=(bl(u,2.)+bl(u,4.)*.8+bl(u,5.)*.5)*blm;O=vec4(pow(clamp(c,0.,1.),vec3(1./2.2)),1.);}
