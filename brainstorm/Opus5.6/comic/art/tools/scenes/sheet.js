// design-sheet views of the wanderer
const {G,v}=require('./turn.js');
const plate={mask:true};
const A=(n,a,p={},x={})=>({...v(n,a,p),...plate,w:620,h:1180,tgt:[0,1.09,0],fov:22.6,...x});
const H=(n,a,p,x={})=>({name:n,w:560,h:560,mask:true,glsl:G,cam:[Math.sin(a)*2.2,1.68,Math.cos(a)*2.2],tgt:[0,1.635,0],fov:13.5,sun:[Math.sin(a+.8)*.8,.5,Math.cos(a+.8)*.8],ao:.012,pose:{pole:null,...p},look:{line:2.6,fog:[.93,.88,.76]},...x});
const grip={curl:1.3,gripL:{dir:[0,0,1],pole:[-.02,1,-.03],len:2.05}};
const J={elbL:[.34,1.15,.05],handL:[.40,1.20,.22]};
module.exports=[
 A('front',0,{...grip,joints:J}),A('tq',.7,{...grip,joints:J}),A('side',1.57,{...grip,joints:J}),A('back',3.14,{...grip,joints:J}),
 H('on',.55,{}),H('up',.55,{gogglesUp:true}),H('talk',-.5,{gogglesUp:true,mouth:.9,head:[-.1,.08,.08]}),H('hard',.15,{head:[0,.32,-.06]}),
 {name:'hand',w:560,h:560,mask:true,glsl:G,cam:[-.10,1.40,1.45],tgt:[-.165,1.385,.30],fov:14.5,sun:[.42,.33,.88],ao:.015,near:.02,pose:{curl:.16,handDirR:[.16,.97,.12],palmR:[.10,-.10,1.],pole:null,joints:{elbR:[-.34,1.06,.10],handR:[-.17,1.315,.32]}},look:{line:3}},
 {name:'socket',w:560,h:560,mask:true,glsl:G,cam:[1.3,2.75,1.6],tgt:[.36,2.03,.15],fov:12,sun:[.9,.5,.4],ao:.015,pose:{...grip,joints:J},look:{line:3}},
];
