// TEST 2, PANEL 1: Thratta bent over the well, helpless with laughter
const F=require('../../characters/thratta/figure.json');
module.exports={w:616,h:1058,mask:'0',cam:[2.35,1.42,2.35],tgt:[.0,.80,.38],fov:29,sun:[.62,.42,.66],step:.8,ao:.05,shMax:6,
glsl:`
vec2 map(vec3 p){vec2 r=personMap(p);
  vec3 q=p-vec3(0,.0,.72);float a=atan(q.x,q.z);float R=length(q.xz);
  float row=floor(q.y/.17);float st=abs(fract(a*2.55+row*.5)-.5);float gap=min(st*.30,abs(fract(q.y/.17)-.5)<.5?min(fract(q.y/.17),1.-fract(q.y/.17))*.17:1.);
  float w=max(abs(R-.60)-.105,abs(q.y-.32)-.37)-.012+.016*smoothstep(.018,.0,gap)+.02*(noise(p*9.)-.5);
  r=U(r,vec2(w*.8,20.));r=U(r,vec2(p.y-.03*fbm3(p*2.),21.));
  float wall=p.z+p.x*.8+3.4+.05*noise(p*3.);wall=max(wall,p.y-1.55-.25*sin(p.x*.8));r=U(r,vec2(wall,22.));
  vec3 b=p-vec3(.62,.86,.60);b.xz=rot(.5)*b.xz;float bk=max(abs(length(b.xz)-.085-.02*b.y*4.)-.008,abs(b.y)-.095);bk=min(bk,max(length(b.xz)-.08,abs(b.y+.085)-.01));r=U(r,vec2(bk,23.));
  return r;}
vec3 sceneMat(float id,vec3 p,vec3 n,float px,out float ink){ink=0.;
  if(id<20.5){float k=hash1(floor(p.y/.17)*7.+floor(atan(p.x,p.z-.72)*2.55+floor(p.y/.17)*.5));return mix(vec3(.80,.74,.72),vec3(.66,.60,.68),step(.5,k));}
  if(id<21.5){ink=smoothstep(.05,.02,abs(fract(fbm3(p*vec3(1.2,1.,2.4))*6.)-.5))*.4;return vec3(.96,.74,.48);}
  if(id<22.5){ink=smoothstep(.04,.015,abs(fract(p.y*2.2+.5*noise(p*2.))-.5))*.4;return vec3(.93,.60,.42);}
  ink=step(abs(abs(p.y-.86)-.06),.008);return vec3(.62,.42,.28);}
vec4 sky(vec3 rd,vec2 uv,out float id){id=40.;float b=uv.y+.05*sin(uv.x*7.);if(b>.33){id=41.;return vec4(.36,.70,.72,0.);}return vec4(.99,.88,.64,0.);}
`,
pose:{pole:null,pos:[50,0,0]},
people:[{...F,pos:[0,0,-.12],lean:-.85,mouth:1,smile:1,lids:1,browRaise:.8,brow:.5,head:[-.35,.22,.10],curl:.5,
 joints:{elbL:[.42,.92,.42],handL:[.30,.76,.66],elbR:[-.40,.96,.44],handR:[-.20,.78,.68]},handDirL:[-.3,-.05,.95],handDirR:[.35,.0,.95],palmL:[0,-1,0],palmR:[0,-1,0]}],
look:{line:2.8,tone:[.08,.36,0],shade:[.54,.42,.66],hatch:.9}};
