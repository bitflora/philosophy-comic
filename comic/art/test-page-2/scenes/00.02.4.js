// TEST 2, PANEL 4: the fight. He comes down on a fist the size of a house, made of river.
const {SKY,SUN}=require('../../tools/scenes/world.js');const F=require('../../characters/thratta/figure.json');
const nz=v=>{const l=Math.hypot(...v);return v.map(x=>x/l)};const d=nz([-.45,.72,-.52]),f=nz([-d[2],0,d[0]].map(x=>-x)),n=nz([f[1]*d[2]-f[2]*d[1],f[2]*d[0]-f[0]*d[2],f[0]*d[1]-f[1]*d[0]]);
module.exports={w:1896,h:1882,mask:'wanderer',inkScale:1.2,cam:[-1.0,.45,-4.3],tgt:[.18,2.12,1.2],fov:60,sun:[.75,.45,-.35],far:900,step:.7,steps:260,ao:.10,shMax:30,
glsl:`
vec2 water(vec3 p){
  // a clawed hand, palm to us, closing round where he was
  vec3 W=vec3(1.75,.55,2.9);float d=sdEll(p-W-vec3(-.05,1.05,0),vec3(1.0,1.05,.55));d=smin(d,sdCone(p,W,vec3(2.3,-3.2,4.2),.72,1.7),.7);
  for(int i=0;i<4;i++){float k=float(i);vec3 A=W+vec3(.72-.50*k,1.75+.16*sin(k*1.1+.3),0.),B=A+vec3(.42-.30*k,.95+.12*sin(k+.4),-.10),C=B+vec3(.02-.16*k,.62,-.55),E=C+vec3(-.16*k+.05,.18,-.52);
    d=smin(d,sdCone(p,A,B,.34,.28),.16);d=smin(d,sdCone(p,B,C,.28,.22),.06);d=smin(d,sdCone(p,C,E,.22,.09),.05);}
  vec3 T0=W+vec3(-.62,.70,-.1),T1=T0+vec3(-.85,.42,-.25),T2=T1+vec3(-.30,.66,-.30);d=smin(d,sdCone(p,T0,T1,.38,.30),.25);d=smin(d,sdCone(p,T1,T2,.30,.10),.05);
  d+=.045*sin(p.y*5.+2.5*noise(p*1.4)+p.x*3.)+.10*(noise(p*2.2)-.5);
  // foam skirt where it leaves the basin
  d=smin(d,length(vec2(length(p.xz-vec2(2.1,3.9))-1.9,p.y+1.35))-.35-.18*noise(p*2.6),.5);
  for(int i=0;i<12;i++){float k=float(i);vec3 c=vec3(-1.5+3.6*hash1(k+11.),1.3+3.2*hash1(k+21.),1.2+1.8*hash1(k+31.));d=min(d,sdEll(p-c,vec3(.05,.09,.05)*(.6+hash1(k+2.))));}
  return vec2(d*.75,20.);}
vec2 map(vec3 p){
  vec2 r=U(charMap(p),personMap(p));r=U(r,water(p));
  // white terraces stepping up behind
  float R=length(p.xz-vec2(0.,1.));float g=p.y+1.4;if(R>3.)for(int i=0;i<13;i++){float k=float(i);vec2 e=vec2(6.+2.2*k-R,p.y+.5-.9*k);g=min(g,length(max(e,0.))+min(max(e.x,e.y),0.));}
  r=U(r,vec2(g*.8,21.));
  // the ledge he jumped from, with her on it
  float led=sdBox(p-vec3(-2.75,-.72,.1),vec3(1.5,.62,1.3),.06)+.05*(noise(p*3.)-.5);r=U(r,vec2(led,22.));
  return r;}
vec3 sceneMat(float id,vec3 p,vec3 n,float px,out float ink){ink=0.;
  if(id<20.5){float s=p.y*1.5-p.x*.7+1.3*noise(p*.9);float w=.035+px*2.;ink=smoothstep(w,w*.4,abs(fract(s)-.5))*.75;float k=fract(s*.5);vec3 c=k<.5?vec3(.185,.435,.62):vec3(.27,.56,.72);
    if(n.y>.55||noise(p*3.4)>.80)c=vec3(.87,.94,.94);if(noise(p*vec3(5.,9.,5.)+20.)>.86)c=vec3(1.,.79,.30);return c;}
  if(id<21.5){float a=atan(p.x,p.z-1.);if(n.y<.5){ink=step(abs(fract(a*14.)-.5),.03)*.7;float dr=abs(fract(a*7.)-.5);if(dr<.12&&fract((p.y+1.4)/.9)<.6)return vec3(.24,.34,.50);}return n.y>.5&&noise(p*.8)>.55?vec3(.42,.70,.80):vec3(.93,.92,.88);}
  ink=smoothstep(.05,.02,abs(fract(p.y*3.+noise(p*2.))-.5))*.4;return vec3(.90,.86,.80);}
vec4 sky(vec3 rd,vec2 uv,out float id){
  vec2 q=uv-vec2(.02,.16);float a=atan(q.x,q.y),R=length(q);id=40.;
  float k=fract(a*9.+.35*sin(a*13.)+.2*sin(a*31.));float L=.40+.22*hash1(floor(a*9.+.35*sin(a*13.)+.2*sin(a*31.)));
  vec3 c=R<.30?vec3(1.,.95,.76):R<.52?vec3(.99,.82,.50):R<.78?vec3(.97,.62,.38):vec3(.86,.36,.32);
  if(k<.42*smoothstep(L,L+.45,R)){id=41.;c*=vec3(.62,.40,.60);} return vec4(c,0.);}
`,
pose:{pos:[-.50,2.05,.55],yaw:-.55,pitch:.42,roll:.12,wind:1.0,hem:.05,head:[-.15,.30,0],mouth:.8,curl:1.3,
 gripL:{dir:f,palm:n,pole:d,back:.32,len:2.15},handDirR:f.map(x=>-x),palmR:n,
 joints:{elbL:[.37,1.52,.22],handL:[.17,1.66,.44],elbR:[-.30,1.62,.14],handR:[-.045,2.02,.18],kneeL:[.22,.72,.36],ankL:[.26,.40,.10],kneeR:[-.20,.52,-.06],ankR:[-.30,.30,-.40]}},
people:[{...F,pos:[-2.05,-.10,.1],yaw:-1.2,mouth:.9,smile:-.2,lids:.05,brow:.9,browRaise:.8,head:[0,-.35,0],curl:.3,joints:{elbL:[.48,1.38,.12],handL:[.50,1.66,.28],elbR:[-.46,1.40,.12],handR:[-.42,1.68,.28]},palmL:[0,.2,1],palmR:[0,.2,1]}],
look:{line:2.8,tone:[.08,.34,.0],shade:[.46,.38,.66],fog:[.99,.86,.62],fogR:[14,120,.75,0],hatch:1}};
