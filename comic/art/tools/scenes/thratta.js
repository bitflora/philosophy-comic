const F=require('../../characters/thratta/figure.json');
const G=`
vec2 map(vec3 p){return U(personMap(p),vec2(p.y,30.));}
vec3 sceneMat(float id,vec3 p,vec3 n,float px,out float ink){ink=0.;return vec3(.93,.88,.76);}
vec4 sky(vec3 rd,vec2 uv,out float id){id=50.;return vec4(.93,.88,.76,0.);}
`;
const L={line:2.4,fog:[.93,.88,.76]};
const A=(name,a,p={})=>({name,w:620,h:1080,mask:'0',glsl:G,cam:[Math.sin(a)*6.2,1.0,Math.cos(a)*6.2],tgt:[0,.86,0],fov:18.5,sun:[Math.sin(a+.7)*.8,.75,Math.cos(a+.7)*.8],pose:{pole:null},people:[{...F,...p}],look:L});
const H=(name,a,p={})=>({name,w:560,h:560,mask:'0',glsl:G,cam:[Math.sin(a)*2.2,1.56,Math.cos(a)*2.2],tgt:[0,1.51,0],fov:13.5,sun:[Math.sin(a+.8)*.8,.5,Math.cos(a+.8)*.8],ao:.012,pose:{pole:null},people:[{...F,...p}],look:{...L,line:2.6}});
const hips={joints:{elbL:[.44,1.14,-.10],handL:[.235,.99,.06],elbR:[-.44,1.14,-.10],handR:[-.235,.99,.06]},handDirL:[-.8,-.2,.5],handDirR:[.8,-.2,.5],palmL:[-.5,0,-.8],palmR:[.5,0,-.8],smile:.7,lids:.3};
module.exports=[A('front',0,hips),A('tq',.7,hips),A('side',1.57,hips),A('back',3.14,hips),
 H('grin',.45,{smile:1,mouth:.35,browRaise:.5,lids:.3}),H('laugh',.45,{smile:1,mouth:1,lids:1,browRaise:.8,head:[0,-.25,.1]}),H('shock',.45,{smile:-.35,mouth:.30,lids:0,brow:1.1,browRaise:1.1}),H('sly',.45,{smile:.45,lids:.62,brow:-.4,gaze:[.8,0]}),H('fond',-.5,{smile:.4,lids:.45,brow:.5,browRaise:.2}),H('cross',.2,{smile:-.6,lids:.4,brow:-1.2})];
