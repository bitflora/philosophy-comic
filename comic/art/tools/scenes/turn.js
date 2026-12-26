const G=`
vec2 map(vec3 p){return U(charMap(p),vec2(p.y+.0,30.));}
vec3 sceneMat(float id,vec3 p,vec3 n,float px,out float ink){ink=0.;return vec3(.93,.88,.76);}
vec4 sky(vec3 rd,vec2 uv,out float id){id=50.;return vec4(.93,.88,.76,0.);}
`;
const v=(name,a,x={})=>({name,w:560,h:980,glsl:G,cam:[Math.sin(a)*6.2,1.05,Math.cos(a)*6.2],tgt:[0,.93,0],fov:18.5,sun:[Math.sin(a+.7)*.8,.75,Math.cos(a+.7)*.8],pose:{...x},look:{fog:[.93,.88,.76]}});
module.exports=[v('front',0),v('tq',.7),v('side',1.57),v('back',3.14)];
module.exports.G=G;module.exports.v=v;
