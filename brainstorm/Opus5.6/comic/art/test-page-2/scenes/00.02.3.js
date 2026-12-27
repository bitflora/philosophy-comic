// TEST 2, PANEL 3: the grin is back. Two characters in one shot.
const F=require('../../characters/thratta/figure.json');
module.exports={w:616,h:1058,mask:'0',cam:[.18,1.38,4.1],tgt:[.17,1.16,0],fov:29,sun:[.62,.42,.66],ao:.02,shMax:4,step:.8,
glsl:`
vec2 map(vec3 p){vec2 r=U(charMap(p),personMap(p));r=U(r,vec2(p.y,21.));return U(r,vec2(max(p.z+2.6+.05*noise(p*3.),p.y-1.35-.2*sin(p.x*1.1)),22.));}
vec3 sceneMat(float id,vec3 p,vec3 n,float px,out float ink){ink=id>21.5?smoothstep(.04,.015,abs(fract(p.y*2.2+.5*noise(p*2.))-.5))*.4:0.;return id>21.5?vec3(.93,.60,.42):vec3(.96,.74,.48);}
vec4 sky(vec3 rd,vec2 uv,out float id){id=40.;return vec4(uv.y>.36+.03*sin(uv.x*9.)?vec3(.36,.70,.72):vec3(.99,.88,.64),0.);}
`,
pose:{pos:[-.36,0,-.55],yaw:-.25,gogglesUp:true,head:[-.45,.10,.02],face:{brow:.3,browRaise:.5,lids:.30,gazeX:.8},joints:{elbR:[-.32,1.14,.0],handR:[-.34,.9,.1],elbL:[.34,1.14,.05],handL:[.40,1.18,.22]},gripL:{dir:[0,0,1],pole:[.06,1,-.03]},curl:1.3},
people:[{...F,pos:[.33,0,.35],yaw:.18,mouth:.32,smile:1.15,lids:.3,browRaise:.6,gaze:[-.6,0],head:[.28,-.05,-.12],curl:2,
 joints:{elbL:[.45,1.00,.12],handL:[.30,1.20,.36],elbR:[-.46,1.10,-.06],handR:[-.24,.99,.10]},handDirL:[-.55,.75,.2],palmL:[-.3,0,-.95],handDirR:[.8,-.2,.5],palmR:[.5,0,-.8]}],
look:{line:2.8,tone:[.08,.36,0],shade:[.54,.42,.66]}};
