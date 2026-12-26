// PANEL 1: inside the cave, behind him. Black rock, one hole of light, his shadow reaching back to us.
module.exports={w:1560,h:640,cam:[-1.15,.62,-5.6],tgt:[.25,1.10,2.],fov:46,sun:[-.16,.20,1.],far:60,step:.7,steps:220,shMax:14,ao:.10,
glsl:`
vec2 map(vec3 p){
  vec2 c=vec2(.1+.35*sin(p.z*.28),1.65+.10*sin(p.z*.6));
  vec2 q=p.xy-c; float a=atan(q.x,q.y);
  float R=2.5+.35*sin(a*3.+p.z*.7)+.25*sin(a*5.-p.z*1.1)-.30*smoothstep(2.6,5.5,p.z)+.9*smoothstep(-2.,-6.,p.z);
  float d=R-length(q*vec2(.92,1.)); d+=(fbm3(p*1.5)-.5)*.75; d-=abs(noise(p*vec3(3.,1.3,3.))-.5)*.16;
  // stalactites
  for(int i=0;i<7;i++){float k=float(i);vec3 b=vec3(-2.+k*.72+.3*sin(k*7.),3.7,-1.9+1.9*sin(k*2.3));
    d=smin(d,sdCone(p,b,b-vec3(.05*sin(k),1.0+.7*hash1(k+2.),0),.26,.02),.25);}
  float fl=p.y+.02*sin(p.x*3.+p.z)-.10*(fbm3(p*2.2)-.45); d=smin(d,fl,.30);
  d=max(d,p.z-7.);
  return U(vec2(d,20.),charMap(p));
}
vec3 sceneMat(float id,vec3 p,vec3 n,float px,out float ink){
  float s=p.y*3.2+fbm3(p*.8)*2.5; ink=smoothstep(.055,.02,abs(fract(s)-.5))*.55;
  float g=smoothstep(-6.,5.,p.z); return mix(vec3(.17,.14,.30),vec3(.86,.50,.36),floor(g*5.)/5.);
}
vec4 sky(vec3 rd,vec2 uv,out float id){id=40.;vec3 c=vec3(1.,.93,.70);float r=length((rd.xy/rd.z)-vec2(.02,.10));
  if(r<.055){id=41.;c=vec3(1.,.74,.26);}else if(r<.085){id=42.;c=vec3(1.,.86,.48);} return vec4(c,0.);}
`,
pose:{pos:[-.05,.02,.6],yaw:0,wind:-.12,head:[.15,.12,0],curl:1.3,gripL:{dir:[-.1,0,1],pole:[-.03,1,-.06]},joints:{elbL:[.33,1.18,.05],handL:[.39,1.12,.22],elbR:[-.32,1.17,-.02],handR:[-.40,.93,.03],kneeL:[.11,.50,-.08],ankL:[.13,.12,-.32],kneeR:[-.10,.52,.14],ankR:[-.10,.10,.16]}},
look:{line:2.6,ink:[.045,.03,.09],shade:[.26,.22,.50],lit:[1.15,1.05,.95],tone:[.10,.45,1.],hatch:.75,rim:[1.,.88,.62]}};
