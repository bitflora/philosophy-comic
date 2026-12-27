// PANEL 3: the light hits him. Goggles on, forearm up, teeth set.
module.exports={w:780,h:700,mask:true,cam:[.62,1.66,1.62],tgt:[.035,1.727,.06],fov:24.25,sun:[-.55,.45,.70],step:.8,ao:.012,shMax:3,
glsl:`
vec2 map(vec3 p){return charMap(p);}
vec3 sceneMat(float id,vec3 p,vec3 n,float px,out float ink){ink=0.;return vec3(1);}
vec4 sky(vec3 rd,vec2 uv,out float id){id=40.;vec2 q=uv-vec2(-.76,.40);float a=atan(q.x,q.y);float s=step(.5,fract(a*7.+.25*sin(a*9.)));
  float R=length(q);vec3 c=mix(vec3(.16,.12,.32),vec3(.30,.18,.42),s);if(R<1.05+.05*s)c=mix(vec3(.80,.30,.32),vec3(.95,.48,.32),s);if(R<.72+.04*s)c=mix(vec3(.98,.74,.36),vec3(1.,.90,.58),s);return vec4(c,0.);}
`,
pose:{head:[-.18,.10,.05],mouth:.35,curl:1.3,gripL:{dir:[-.55,.05,.8],palm:[-.8,0,-.55],pole:[-.05,1,-.04],foot:-.30,len:2.27},joints:{elbL:[.37,1.17,.10],handL:[.335,1.43,.20]}},
look:{line:3.0,shade:[.42,.34,.62],lit:[1.08,1.0,.86],tone:[.14,.5,0.],rim:[1.,.93,.70],hatch:1}};
