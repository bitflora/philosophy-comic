// TEST 2, PANEL 2: she sees him, and for one panel the laugh is gone
const F=require('../../characters/thratta/figure.json');
module.exports={w:616,h:1058,mask:'0',cam:[.30,1.37,2.5],tgt:[.0,1.29,0],fov:20,sun:[.62,.42,.66],ao:.014,shMax:3,
glsl:`
vec2 map(vec3 p){return personMap(p);}
vec3 sceneMat(float id,vec3 p,vec3 n,float px,out float ink){ink=0.;return vec3(1);}
vec4 sky(vec3 rd,vec2 uv,out float id){id=40.;vec2 q=uv-vec2(.0,.14);float r=length(q*vec2(1.,.8));float k=floor(r*7.);return vec4(mix(vec3(.93,.86,.78),vec3(.42,.36,.56),clamp(k/5.,0.,1.)),0.);}
`,
pose:{pole:null,pos:[50,0,0]},
people:[{...F,mouth:.28,smile:-.45,lids:0,brow:1.3,browRaise:1.1,gaze:[-.1,.1],head:[-.10,-.05,.05],curl:.7,joints:{elbL:[.40,1.02,.10],handL:[.10,1.20,.27],elbR:[-.40,1.08,.0],handR:[-.42,.84,.12]},handDirL:[-.75,.6,.1],palmL:[-.1,0,-1]}],
look:{line:3,tone:[.10,.40,0],shade:[.52,.42,.66]}};
