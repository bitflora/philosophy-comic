// PANEL 2: his own hand held up against the light. A burn scar across the palm; the wrist is clean.
module.exports={w:760,h:560,cam:[-.10,1.42,1.45],tgt:[-.150,1.385,.30],fov:16.5,sun:[.42,.23,.88],step:.75,ao:.015,shMax:2,near:.02,
glsl:`
vec2 map(vec3 p){return U(charMap(p),vec2(p.z+1.2,20.));}
vec3 sceneMat(float id,vec3 p,vec3 n,float px,out float ink){ink=0.;return vec3(.40,.27,.44);}
vec4 sky(vec3 rd,vec2 uv,out float id){id=40.;return vec4(.95,.75,.5,0.);}
`,
pose:{curl:.16,handDirR:[.16,.97,.12],palmR:[.10,-.10,1.],joints:{elbR:[-.34,1.06,.10],handR:[-.17,1.315,.32],elbL:[.36,1.14,-.05],handL:[.40,1.05,.12]},pole:null},
look:{line:3.2,shade:[.50,.40,.64],tone:[.10,.40,0],hatch:1}};
