// PANEL 4: the splash. He stands on the lip of the cave; the whole planet is in front of him.
module.exports={w:1560,h:1330,mask:true,cam:[-.25,2.35,-5.2],tgt:[-.10,1.45,4.],fov:52,sun:[.40,.23,.88],far:2600,step:.8,steps:260,shMax:120,ao:.12,
glsl:`
float mesa(vec3 p,vec3 c,float h,float r,float s){vec3 q=p-c;float a=atan(q.x,q.z);float y=clamp(q.y/h,0.,1.);
  float w=r*(1.15-.50*y+.30*smoothstep(.76,.84,y)+.035*sin(y*30.+s))*(1.+.10*sin(a*3.+s)+.06*sin(a*7.+s*2.)+.03*sin(a*17.));
  return max(length(q.xz)-w,abs(q.y-h*.5)-h*.5)*.7;}
float ground(vec2 x){return -42.+9.*fbm2(x*.012+3.)+1.6*sin(x.x*.09+3.*fbm2(x*.02))*smoothstep(30.,120.,x.y);}
vec2 map(vec3 p){
  vec2 r=charMap(p);
  // cave mouth frame + ledge
  if(p.z<14.){
    float n=fbm3(p*.9);
    float led=max(p.y+.02-.16*(fbm3(p*1.8)-.45)-.05*n, length(p.xz-vec2(-.6,-2.2))-4.6-1.1*sin(atan(p.x,p.z)*3.+1.)*.5+(-p.y)*-.10);
    led=max(led,-(p.y+9.+3.*n));
    vec2 q=(p.xy-vec2(-.55,1.75))*vec2(.80,1.); float hole=3.15+.35*sin(atan(q.x,q.y)*4.+.5)+.25*sin(atan(q.x,q.y)*7.);
    float wall=max(hole-length(q)+(n-.5)*1.1,abs(p.z+2.6)-.9); 
    r=U(r,vec2(min(led,wall)*.8,20.));
  } else r=U(r,vec2(p.z-8.,20.));
  if(p.z<-1.&&r.x<1.)return r;
  float g=(p.y-ground(p.xz))*.75; float far=max(p.z-9.,0.);
  if(p.z<20.)g=max(g,1.+(18.-p.z)*.4);
  r=U(r,vec2(g,21.));
  // mushroom mesas
  float m=mesa(p,vec3(92.,-42.,130.),58.,15.,1.); m=min(m,mesa(p,vec3(140.,-42.,190.),88.,20.,2.3)); m=min(m,mesa(p,vec3(-88.,-42.,190.),64.,20.,4.1));
  m=min(m,mesa(p,vec3(-46.,-42.,96.),22.,9.,.4)); m=min(m,mesa(p,vec3(215.,-42.,340.),120.,34.,5.)); m=min(m,mesa(p,vec3(-190.,-42.,380.),110.,38.,3.)); m=min(m,mesa(p,vec3(24.,-42.,250.),30.,14.,2.));
  // natural arch
  vec3 aq=p-vec3(-88.,14.,190.); aq.xz=rot(.35)*aq.xz; vec2 ae=vec2(aq.x+40.,max(aq.y,0.)*1.15); float ar=length(vec2(length(ae)-40.,aq.z))-6.5-1.2*sin(aq.x*.3)-1.5*smoothstep(0.,-40.,aq.y); m=smin(m,ar*.6,8.);
  r=U(r,vec2(m,22.));
  // the city
  vec3 c=p-vec3(-46.,-34.,520.); float cd=length(c.xz)-75.; if(cd>30.)r=U(r,vec2(cd,25.)); else{
    float d=max(length(c.xz)-60.,c.y-9.);
    for(int i=0;i<13;i++){float k=float(i);float a=k*2.4;float rr=6.*sqrt(k)*1.9;float h=(118.-rr*1.75)*(.75+.5*hash1(k+1.));vec3 q=c-vec3(cos(a)*rr,0.,sin(a)*rr);float w=6.8-rr*.05;
      float y=clamp(q.y/h,0.,1.);d=min(d,max(length(q.xz)-w*(1.-.72*y*y)-1.1*step(.93,fract(q.y*.07)),q.y-h));
      d=min(d,length(q-vec3(0,h,0))-(k<1.?9.:3.2*hash1(k+7.)+1.2));}
    r=U(r,vec2(d*.8,25.));
    vec3 hq=c-vec3(0,95.,0);hq.xy=rot(.32)*hq.xy;r=U(r,vec2(sdTor(hq,46.,1.7),26.));}
  return r;
}
vec3 sceneMat(float id,vec3 p,vec3 n,float px,out float ink){ink=0.;
  if(id<20.5){float s=p.y*2.3+fbm3(p*.8)*2.2;ink=smoothstep(.06,.02,abs(fract(s)-.5))*.5*step(n.y,.75);return p.z<-.9&&p.y>.25?vec3(.46,.28,.40):vec3(.90,.58,.40);}
  if(id<21.5){float s=sin(p.x*.09+3.*fbm2(p.xz*.02))*.5+.5+p.z*.012;float w=clamp(px*.16,.01,.5);ink=smoothstep(w*1.6,w*.6,abs(fract(s*3.)-.5))*.55*step(p.z,330.);
    float rv=p.x-(-34.+46.*sin(p.z*.017+.6)*smoothstep(520.,120.,p.z)-20.*smoothstep(100.,500.,p.z)),rw=4.+p.z*.012;if(abs(rv)<rw){ink=smoothstep(.10,.06,abs(fract(rv*.16+.3*sin(p.z*.1))-.5))*.4;return vec3(.36,.70,.72);}if(abs(rv)<rw+px*3.)ink=1.;
    return mix(vec3(.96,.74,.44),vec3(.95,.60,.44),step(.52,fbm2(p.xz*.018)));}
  if(id<22.5){float s=p.y*.16+.5*noise(p*.06);float f=fract(s);float w=px*.16*2.;ink=smoothstep(w*1.5,w*.5,abs(f-.5))*.8;float b=fract(floor(s)*.37);return b<.33?vec3(.86,.38,.32):b<.66?vec3(.95,.58,.38):vec3(.74,.30,.36);}
  if(id<23.5)return vec3(.34,.44,.52);
  if(id<24.5)return n.y>.7?vec3(.40,.66,.52):vec3(.68,.46,.58);
  if(id<25.5){ink=(fract(p.y*.14)<.10?.5:0.);return vec3(.93,.88,.80);}
  return vec3(.98,.80,.30);}
vec4 sky(vec3 rd,vec2 uv,out float id){id=40.;
  float y=rd.y; float bnd=floor(clamp((y+.05)*9.+.35*fbm2(rd.xy*vec2(5.,26.)),0.,6.)); id=40.; 
  vec3 c=bnd<1.?vec3(1.,.88,.62):bnd<2.?vec3(.99,.80,.58):bnd<3.?vec3(.80,.83,.70):bnd<4.?vec3(.52,.78,.74):bnd<5.?vec3(.32,.66,.70):vec3(.20,.52,.62);
  vec2 s=rd.xy/rd.z; // +x is screen left
  // the sun: low, amber, never moves
  vec2 su=s-uSun.xy/uSun.z; float sr=length(su); 
  if(sr<.30){c=mix(c,vec3(1.,.90,.55),.55);id=41.;} if(sr<.19){c=vec3(1.,.86,.48);id=42.;} if(sr<.085){c=vec3(1.,.72,.24);id=43.;}
  // eight nested rings, turned like a bowl
  for(int i=7;i>=0;i--){float k=float(i);vec2 g=s-vec2(-.10+.012*k,-.06);g=rot(-.22+.05*k*sin(k*2.1))*g;float R=.30+.115*k;float e=length(g*vec2(1.,1.18+.05*sin(k*3.)));
    float w=.020+.010*hash1(k+2.);float dd=abs(e-R);if(dd<w){id=50.+k;float t=atan(g.x,g.y);
      vec3 rc=mod(k,4.)<1.?vec3(.97,.94,.84):mod(k,4.)<2.?vec3(.93,.55,.42):mod(k,4.)<3.?vec3(.98,.78,.42):vec3(.42,.62,.68);
      c=rc; if(e<R-w*.35)c*=vec3(.70,.62,.78); if(abs(fract(t*(9.+k*3.))-.5)<.035&&dd<w*.6)c*=.45; if(abs(e-R-w*.45)<.0022)c*=.4;}}
  // flat clouds
  float cl=fbm2(vec2(s.x*2.2+3.,s.y*13.));float cy=s.y; if(cl>.60&&cy>.02&&cy<.30&&id<43.){id=48.;c=cl>.66?vec3(1.,.97,.88):vec3(.98,.86,.74);}
  return vec4(c,0.);}
`,
pose:{pos:[-1.0,0,.2],yaw:.15,wind:.45,head:[.30,-.12,0],curl:1.3,gripL:{dir:[0,0,1],pole:[-.03,1,-.05],len:2.4},joints:{elbL:[.36,1.18,-.02],handL:[.41,1.20,.18],elbR:[-.40,1.42,.16],handR:[-.135,1.66,.25],kneeL:[.15,.50,.03],ankL:[.21,.10,-.04],kneeR:[-.15,.50,.06],ankR:[-.21,.10,.08]},palmR:[.1,-.8,.4]},
look:{line:2.5,ink:[.08,.05,.14],shade:[.60,.46,.70],lit:[1.05,1.,.93],fog:[.99,.84,.64],fogR:[90,900,.80,0],tone:[.05,.13,0],hatch:.95}};
