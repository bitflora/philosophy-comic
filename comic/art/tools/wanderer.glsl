// ---------- THE WANDERER : one 3D figure, posed per panel, so he never drifts ----------
// faces +z, his left is +x, feet at y=0, 1.8 units tall
uniform vec3 uJ[8];     // elbL handL elbR handR kneeL ankL kneeR ankR
uniform vec3 uPalm[2];  // palm normals L R
uniform vec3 uHead;     // yaw pitch roll
uniform vec4 uOpt;      // x goggles(0 on eyes,1 up)  y wind  z patches  w curl of fingers
uniform vec4 uCh;       // position xyz, yaw
uniform float uShow;
uniform vec4 uMouth;    // x open  y corner(+smile)  z unused  w hem lift
uniform vec3 uPole[2];  // foot and top of the pole, character space
uniform float uPoleOn;
uniform vec4 uFace;     // brow(+worried -angry) browRaise lids(0 wide 1 shut) gazeX
uniform vec2 uTilt;     // whole-body pitch, roll about the hips
uniform vec3 uHF[2];    // hand directions, zero = follow the forearm
vec3 hdir(int i){vec3 f=uHF[i];return dot(f,f)>.01?normalize(f):normalize(uJ[i*2+1]-uJ[i*2]);}
#define M_SKIN 1.
#define M_HAIR 2.
#define M_LOCK 3.
#define M_GOG 4.
#define M_PON 5.
#define M_COWL 6.
#define M_TRO 7.
#define M_WRAP 8.
#define M_IRON 9.
#define M_BEARD 10.
#define M_EYE 11.
#define M_LIP 12.
#define M_STRAP 13.
#define M_WOOD 14.
#define M_SOLE 15.
vec3 toChar(vec3 p){p-=uCh.xyz;p.xz=rot(uCh.w)*p.xz;p.y-=.9;p.yz=rot(-uTilt.x)*p.yz;p.xy=rot(uTilt.y)*p.xy;p.y+=.9;return p;}
vec3 toHead(vec3 p){p-=vec3(0,1.53,.0);p.xz=rot(uHead.x)*p.xz;p.yz=rot(-uHead.y)*p.yz;p.xy=rot(uHead.z)*p.xy;return p-vec3(0,.135,.025);}
float ponR(float t,float a,out float f){
  f=sin(a*7.+sin(a*2.+.6)*1.7+t*1.3)*.6+sin(a*13.+1.+t*2.)*.25;
  float rx=mix(.10,.335,pow(t,.5)),rz=mix(.10,.265,pow(t,.72));
  vec2 d=vec2(sin(a),cos(a));
  return 1./length(d/vec2(rx,rz))+f*.045*t*t+f*.006;
}
vec2 headMap(vec3 h){
  float sk=sdEll(h-vec3(0,.035,-.012),vec3(.082,.100,.100));
  float jw=sdEll(h-vec3(0,-.045,.028),vec3(.060,.080,.064));
  float f=smin(sk,jw,.05);
  vec3 m=vec3(abs(h.x),h.yz);
  f=smin(f,sdSph(m-vec3(.046,-.018,.058),.020),.03);
  f=smin(f,sdCap(m,vec3(0,.030,.086),vec3(.045,.026,.070),.011),.022);
  f=smax(f,-sdEll(m-vec3(.033,.004,.094),vec3(.020,.013,.018)),.016);
  f=smin(f,sdCone(h,vec3(0,.018,.088),vec3(0,-.028,.114),.007,.0125),.012);
  f=smin(f,sdSph(m-vec3(.011,-.031,.100),.0085),.008);
  f=smin(f,sdSph(h-vec3(0,-.112,.064),.024),.03);
  float mo=uMouth.x;
  f=smax(f,-sdEll(h-vec3(0,-.071,.094),vec3(.023,.0035+.016*mo,.022)),.005);
  f=smin(f,sdEll(m-vec3(.084,.0,-.008),vec3(.010,.028,.018)),.008);
  vec2 r=vec2(f,M_SKIN);
  // eyes
  vec3 ec=m-vec3(.033,.003,.0725); r=U(r,vec2(sdSph(ec,.0155),M_EYE));
  float lid=max(sdSph(ec,.0182),-(ec.y-mix(.0125,-.0065,uFace.z)+uFace.x*ec.x*.35)); lid=min(lid,max(sdSph(ec,.0180),ec.y+.0085-.003*uFace.z)); if(uFace.z>.9)lid=sdSph(ec,.0182);
  r=U(r,vec2(lid,M_SKIN));
  r=U(r,vec2(smin(sdCone(m,vec3(.012,.026+.013*uFace.y+.010*uFace.x,.098),vec3(.038,.033+.014*uFace.y,.088),.0060,.0068),sdCone(m,vec3(.038,.033+.014*uFace.y,.088),vec3(.060,.024+.011*uFace.y-.008*uFace.x,.070),.0068,.003),.004),M_BEARD));
  // beard: a shell over the jaw, open around the mouth
  float be=sdEll(h-vec3(0,-.066,.026),vec3(.069,.086,.071))+.0035*sin(h.x*230.+sin(h.y*90.))*step(h.y,-.02);
  be=smin(be,sdCone(h,vec3(0,-.11,.07),vec3(.004,-.165,.078),.026,.006),.03);
  be=smax(be,h.y+.034-.055*smoothstep(.030,.066,m.x),.01);
  be=smax(be,-sdEll(h-vec3(0,-.069,.112),vec3(.027,.012+.012*mo,.045)),.006);
  r=U(r,vec2(be,M_BEARD));
  // moustache
  r=U(r,vec2(sdCone(m,vec3(.004,-.048,.103),vec3(.036,-.064+.01*uMouth.y,.080),.0085,.004),M_BEARD));
  // hair: swept mass + locks
  float ha=sdEll(h-vec3(0,.056,-.026),vec3(.096,.098,.108));
  ha+=.004*sin(atan(h.x,h.y-.0)*22.+h.z*30.);
  ha=smax(ha,(h.z-.066)*.8+(h.y-.075)*-.75,.012);
  ha=smax(ha,-(h.y+.05),.02);
  ha=smin(ha,sdCone(h,vec3(.03,.13,.03),vec3(.075,.185,-.05),.035,.004),.02);
  ha=smin(ha,sdCone(h,vec3(-.04,.12,.02),vec3(-.10,.165,-.06),.034,.004),.02);
  ha=smin(ha,sdCone(h,vec3(0.,.12,-.06),vec3(.02,.17,-.16),.045,.004),.02);
  ha=smin(ha,sdCone(h,vec3(.06,.06,-.08),vec3(.12,.05,-.16),.04,.004),.02);
  ha=smin(ha,sdCone(h,vec3(-.06,.05,-.08),vec3(-.12,.02,-.16),.04,.004),.02);
  ha=smin(ha,sdCone(h,vec3(0.,0.,-.09),vec3(.02,-.07,-.155),.045,.006),.02);
  ha=smin(ha,sdCone(h,vec3(-.055,.10,.055),vec3(-.082,.045,.078),.020,.003),.012);
  r=U(r,vec2(ha,M_HAIR));
  r=U(r,vec2(smin(sdCone(h,vec3(.018,.150,.010),vec3(.052,.118,.066),.016,.016),sdCone(h,vec3(.052,.118,.066),vec3(.070,.058,.092),.016,.002),.012),M_LOCK));
  // slit goggles
  vec3 g=h; if(uOpt.x>.5){g-=vec3(0,.082,-.004); g.yz=rot(.30)*g.yz; g*=vec3(.98,1.,.95);}
  float band=max(abs(sdEll(g-vec3(0,.006,-.012),vec3(.098,.16,.108)))-.004,abs(g.y-.006)-.010);
  r=U(r,vec2(band,M_STRAP));
  vec3 gg=g-vec3(0,.004,.0);
  float gl=max(abs(length(gg.xz*vec2(1.,.88)-vec2(0,.002))-.094)-.009,abs(gg.y)-(.025-.010*smoothstep(.02,.0,abs(gg.x))));
  gl=max(gl,.034-gg.z);
  gl=max(gl,-max(abs(gg.y)-.0036,abs(abs(gg.x)-.038)-.026));
  r=U(r,vec2(gl-.002,M_GOG));
  return r;
}
float handSDF(vec3 p,vec3 w,vec3 f,vec3 n,float side,float c){
  vec3 s=normalize(cross(f,n)); n=normalize(cross(s,f)); vec3 q=p-w; q=vec3(dot(q,s)*side,dot(q,f),dot(q,n));
  float d=sdBox(q-vec3(0,.048,0),vec3(.041,.046,.0145),.013);
  for(int i=0;i<4;i++){float x=-.031+.0205*float(i);float L=(i==0?.058:(i==3?.062:.073));
    vec3 a=vec3(x,.092,0),b=vec3(x*1.12,.092+L*.55*cos(c*.8),L*.55*sin(c*.8)),e=b+vec3(x*.05,L*.5*cos(c*1.9),L*.5*sin(c*1.9));
    d=smin(d,sdCone(q,a,b,.0105,.0095),.006); d=min(d,sdCone(q,b,e,.0095,.0075));}
  vec3 ta=vec3(.036,.028,.006),tb=vec3(.066,.066,.016),tc=vec3(.070,.098,.022);
  d=smin(d,sdCone(q,ta,tb,.015,.0115),.014); d=smin(d,sdCone(q,tb,tc,.0115,.008),.004);
  return d;
}
vec2 legMap(vec3 p,vec3 hip,vec3 k,vec3 a,float sd){
  float fl=.004*sin(p.y*70.+p.x*40.);
  float d=smin(sdCone(p,hip,k,.100,.082),sdCone(p,k,mix(k,a,.60),.084,.076),.04)+fl; d=max(d,dot(p-mix(k,a,.60),normalize(a-k))-.012);
  vec2 r=vec2(d,M_TRO);
  r=U(r,vec2(smin(sdCone(p,mix(k,a,.3),a,.050,.036),sdSph(p-a-vec3(sd*.026,-.004,-.004),.017),.02),M_SKIN));
  vec3 q=p-a; q.xz=rot(sd*.30)*q.xz;
  float f=smin(sdCone(q,vec3(0,-.03,-.022),vec3(0,-.048,.08),.040,.034),sdCone(q,vec3(0,-.048,.08),vec3(0,-.062,.135),.036,.024),.03);
  f=max(f,-(q.y+.082));
  float sl=max(max(length(q.xz*vec2(1.7,1.)-vec2(0,.058))-.108,abs(q.y+.088)-.010),-1.);
  r=U(r,vec2(sl,M_SOLE));
  float st=max(f-.006,min(abs(q.z-.075)-.013,abs(q.y-.0+q.z*.25)-.012));
  r=U(r,vec2(st,M_STRAP));
  r=U(r,vec2(f,M_SKIN));
  return r;
}
vec2 charMap(vec3 w){
  vec3 p=toChar(w);
  float bd=sdCap(p,vec3(0,.2,0),vec3(0,1.6,0),.62); if(bd>.35)return vec2(bd,M_PON);
  vec2 r=vec2(1e3,0.);
  vec3 h=toHead(p); if(length(h)<.42)r=headMap(h); else r=vec2(length(h)-.24,M_HAIR);
  // neck
  r=U(r,vec2(sdCone(p,vec3(0,1.44,-.01),vec3(0,1.60,.012),.056,.050),M_SKIN));
  // cowl
  vec3 c=p-vec3(0,1.475,.012); c.yz=rot(.22)*c.yz; float ca=atan(c.x,c.z);
  float cw=sdTor(c*vec3(.88,1.,1.),.098+.010*sin(ca*3.+.5),.043+.007*sin(ca*5.+c.y*50.)+.004*sin(ca*11.));
  c.y+=.045; cw=smin(cw,sdTor(c*vec3(.82,1.,.95),.125+.012*sin(ca*2.+2.),.036+.006*sin(ca*7.+1.)),.012);
  r=U(r,vec2(cw*.8,M_COWL));
  // poncho
  float y=p.y,ys=y-.16*p.x*smoothstep(1.0,1.35,y),t=clamp((1.50-ys)/.80,0.,1.3); vec3 q=p; q.x-=uOpt.y*t*t*.30; q.z+=abs(uOpt.y)*t*t*.10;
  float a=atan(q.x,q.z),f; float R=ponR(t,a,f);
  float hem=.66-.16*smoothstep(-.2,-1.,cos(a))+.05*sin(a*2.+.8)+.012*sin(a*23.)+uMouth.w;
  float d=length(q.xz)-R;
  vec3 sL=vec3(.185,1.425,0),sR=vec3(-.185,1.370,0);
  float ar=min(sdCone(p,sL,uJ[0],.070,.088),sdCone(p,sR,uJ[2],.070,.088));
  // cloth hangs from raised arms
  vec3 dl=mix(sL,uJ[0],.75)-vec3(0,.17,0),dr=mix(sR,uJ[2],.75)-vec3(0,.17,0);
  ar=min(ar,min(sdCap(p,mix(sL,uJ[0],.8),dl,.055),sdCap(p,mix(sR,uJ[2],.8),dr,.055)));
  d=smin(d,ar+.006*sin(p.y*45.+p.x*30.),.13);
  d=max(d,y-1.50);
  float sh=max(abs(d+.008)-.008,hem-y);
  r=U(r,vec2(sh*.62,M_PON));
  // torso under the cloth
  r=U(r,vec2(sdCone(p,vec3(0,1.32,0),vec3(0,.92,0),.135,.125),M_TRO));
  // forearms + hands
  for(int i=0;i<2;i++){vec3 e=uJ[i*2],hd=uJ[i*2+1],fd=normalize(hd-e);
    r=U(r,vec2(sdCone(p,e,mix(e,hd,.96),.050,.030),M_SKIN));
    if(length(p-hd)<.34)r=U(r,vec2(handSDF(p,hd,hdir(i),uPalm[i],i==0?-1.:1.,uOpt.w),M_SKIN)); else r=U(r,vec2(length(p-hd)-.2,M_SKIN));}
  r=U(r,legMap(p,vec3(.085,.90,0),uJ[4],uJ[5],1.));
  r=U(r,legMap(p,vec3(-.085,.90,0),uJ[6],uJ[7],-1.));
  // the pole and its empty iron socket
  if(uPoleOn>.5){vec3 b=uPole[0],t=uPole[1],ax=normalize(t-b);float L=length(t-b),h=dot(p-b,ax);float rr=length(p-b-ax*h);
    r=U(r,vec2(max(rr-.0165-.002*sin(h*19.)-.0015*sin(h*47.),abs(h-L*.5)-L*.5),M_WOOD));
    float so=max(rr-.036-.018*smoothstep(L-.02,L+.13,h),abs(h-L-.04)-.105); so=max(so,-max(rr-.028-.016*smoothstep(L,L+.13,h),L+.02-h));
    so=min(so,max(rr-.048,abs(abs(h-L-.01)-.05)-.011)); so=min(so,sdSph(p-b-ax*(L+.02)-normalize(cross(ax,vec3(.3,0,1)))*.050,.015));
    r=U(r,vec2(so*.8,M_IRON));}
  return r;
}
vec3 charMat(float id,vec3 w,vec3 n,float px,out float ink){
  vec3 p=toChar(w); ink=0.;
  if(id==M_SKIN){for(int i=0;i<2;i++){vec3 f=hdir(i),m=uPalm[i];float sd=i==0?-1.:1.;vec3 s=normalize(cross(f,m));m=normalize(cross(s,f));vec3 q=p-uJ[i*2+1];q=vec3(dot(q,s)*sd,dot(q,f),dot(q,m));
      if(length(q-vec3(0,.05,0))<.11){float e=q.y-.052-.18*q.x+.0022*sin(q.x*150.)+.0016*sin(q.x*390.+1.);
        float side=q.z; if(side>.004&&abs(e)<.0165&&abs(q.x)<.046){ink=smoothstep(.0025,.0010,abs(abs(e)-.0148))+.8*smoothstep(.0014,.0004,abs(sin(q.x*120.+e*160.)*.012))*step(abs(e),.012);return mix(uSkin,vec3(.98,.66,.58),.75);}
        if(side>.004){float l=min(abs(q.y-.030+.55*q.x+6.*q.x*q.x),abs(q.y-.078+5.*q.x*q.x));ink=smoothstep(.0012,.0004,l)*.8;}
        return uSkin;}}
    return uSkin;}
  if(id==M_WOOD){ink=smoothstep(.93,.99,sin(p.y*70.+sin(p.y*13.)*3.+p.x*200.))*.6;return vec3(.55,.36,.24);}
  if(id==M_SOLE)return vec3(.62,.46,.30);
  if(id==M_HAIR||id==M_BEARD){vec3 h=toHead(p);float s=id==M_HAIR?sin(atan(h.x,h.y)*30.+h.z*46.+sin(h.z*20.)*1.4):sin(h.x*260.+sin(h.y*70.)*1.5);
    return s>.80?uHair*1.9+.03:uHair;}
  if(id==M_LOCK)return vec3(.96,.94,.88);
  if(id==M_GOG)return vec3(.95,.90,.76);
  if(id==M_STRAP)return vec3(.36,.24,.20);
  if(id==M_EYE){vec3 h=toHead(p);vec2 e=vec2(h.x-sign(h.x)*.033-uFace.w*.007,h.y-.003);float d=length(e);return d<.0040?vec3(.04):(d<.0088?vec3(.80,.55,.18):vec3(.97,.95,.90));}
  if(id==M_COWL)return uCowl;
  if(id==M_TRO)return uTro;
  if(id==M_WRAP){float s=sin(p.y*150.+p.x*25.);ink=smoothstep(.93,.99,s)*.8;return vec3(.86,.78,.62);}
  if(id==M_IRON)return vec3(.42,.46,.52);
  if(id==M_PON){
    float a=atan(p.x,p.z); float y=p.y-.05*sin(a*2.+.8)+.16*smoothstep(-.2,-1.,cos(a))-uMouth.w; vec3 c=uPon;
    if(abs(y-.775)<.022||abs(y-.832)<.007)c=uStripe;
    if(p.z>0.&&p.y<1.36){float sx=p.x-.035-.02*sin(p.y*6.);ink=smoothstep(.0045,.002,abs(sx));
      for(int i=0;i<3;i++){vec2 e=vec2(sx,p.y-1.27+.13*float(i));if(abs(e.x)<.034&&abs(e.y)<.0085){c=vec3(.90,.83,.66);ink=0.;}if(abs(max(abs(e.x)-.034,abs(e.y)-.0085))<.0028)ink=1.;}}
    // coarse weave flecks
    float w=sin(p.y*260.)*sin(a*150.);ink=max(ink,step(.93,w)*step(.55,noise(p*30.))*.35);
    return c;}
  return vec3(1,0,1);
}
