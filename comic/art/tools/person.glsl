// ---------- ANYONE ELSE : up to 4 adjustable people, dressed and posed by numbers ----------
// Same axes as the wanderer: faces +z, own left is +x, feet at y=0, 1.8 tall before scaling.
// Ids are negative: -(20*person + part). Parts: 1 skin 2 hair 3 cloth 4 headwear 5 legs 6 eye 7 mouth 8 teeth 9 shoe 10 belt goods
uniform int pN; uniform vec3 pJ[32]; uniform vec4 pPos[4]; uniform vec4 pRot[4]; // pitch roll lean headOnly
uniform vec4 pSize[4]; // height girth headScale hem
uniform vec3 pHead[4]; uniform vec4 pFace[4]; // open smile brow lids
uniform vec4 pLook[4]; // gazeX gazeY browRaise curl
uniform vec4 pStyle[4]; // hair(0 scarf 1 bald 2 short 3 long) beard(0..2) apron flush
uniform vec3 pPalm[8]; uniform vec3 pHF[8]; uniform vec3 pCol[24]; // skin hair cloth apron headwear legs
vec3 pLocal(int i,vec3 w){vec3 p=w-pPos[i].xyz;p.xz=rot(pPos[i].w)*p.xz;p/=pSize[i].x;p.y-=.95;p.yz=rot(-pRot[i].x)*p.yz;p.xy=rot(pRot[i].y)*p.xy;p.y+=.95;return p;}
vec3 pChest(int i,vec3 p){p.y-=.92;p.yz=rot(-pRot[i].z*smoothstep(-.12,.22,p.y))*p.yz;p.y+=.92;return p;}
vec3 pUnchest(int i,vec3 c){c.y-=.92;c.yz=rot(pRot[i].z)*c.yz;c.y+=.92;return c;}
vec3 pHeadL(int i,vec3 c){vec3 p=c-vec3(0,1.52-.16*max(pSize[i].y-1.,0.),.0);p.xz=rot(pHead[i].x)*p.xz;p.yz=rot(-pHead[i].y)*p.yz;p.xy=rot(pHead[i].z)*p.xy;p/=pSize[i].z;return p-vec3(0,.135,.025);}
vec2 pHeadMap(int i,vec3 h){
  float op=pFace[i].x,sm=pFace[i].y,br=pFace[i].z,ld=pFace[i].w,g=pSize[i].y;vec3 m=vec3(abs(h.x),h.yz);
  float dj=.018*op;
  float f=smin(sdEll(h-vec3(0,.035,-.010),vec3(.084,.098,.098)),sdEll(h-vec3(0,-.046-dj*.6,.026),vec3(.058+.012*(g-1.)*1.6,.076+dj*.7-(pStyle[i].y<-.5?.008:0.),.064)),.05);
  f=smin(f,sdSph(m-vec3(.046+.004*sm,-.022+.008*sm,.060),.021+.005*max(sm,0.)),.022);
  f=smin(f,sdCap(m,vec3(0,.030,.084),vec3(.045,.026,.070),.009),.022);
  f=smax(f,-sdEll(m-vec3(.033,.004,.094),vec3(.020,.013,.018)),.016);
  f=smin(f,sdCone(h,vec3(0,.014,.088),vec3(0,-.026,.112),.007,.0145),.012);
  f=smin(f,sdSph(m-vec3(.012,-.030,.098),.0095),.008);
  f=smin(f,sdSph(h-vec3(0,-.112-dj*1.5,.060),.022+.004*(g-1.)),.03);
  f=smin(f,sdEll(m-vec3(.085,.0,-.008),vec3(.010,.026,.018)),.008);
  vec2 r=vec2(1e3,0.);
  float cy=h.y+.069+dj*.55-sm*(9.*h.x*h.x-.004);
  vec3 cq=vec3(h.x,cy,h.z-.090);float hw=.022+.013*max(sm,0.)+.004*op;
  float cav=sdEll(cq,vec3(hw,.0028+.026*op,.030));
  // lips
  float lip=f; lip=smin(lip,sdEll(cq,vec3(hw+.004,.008+.027*op,.020)),.010);
  float skin=smax(lip,-cav,.003);
  r=U(r,vec2(skin,1.)); r=U(r,vec2(f+.013,7.));
  if(op>.12){float tt=max(max(abs(cy-(.0028+.026*op)*.62)-.0065,f+.004),abs(h.x)-hw*.86);r=U(r,vec2(max(tt,-(f+.012)),8.));}
  vec3 ec=m-vec3(.033,.003,.0715);r=U(r,vec2(sdSph(ec,.0158),6.));
  float up=mix(.0125,-.006,ld),lo=mix(-.0105,-.0045,max(ld*.7,sm*.55));
  float lid=max(sdSph(ec,.0186),-(ec.y-up+br*ec.x*.35));lid=min(lid,max(sdSph(ec,.0184),ec.y-lo));
  if(ld>.9)lid=sdSph(ec,.0186); r=U(r,vec2(lid,1.));
  float bz=pLook[i].z*.014;
  r=U(r,vec2(smin(sdCone(m,vec3(.012,.029+bz+br*.010,.096),vec3(.038,.036+bz*1.1,.087),.0036,.0042),sdCone(m,vec3(.038,.036+bz*1.1,.087),vec3(.060,.026+bz*.8-br*.008,.068),.0055,.0025),.004),2.));
  float hs=pStyle[i].x,bd=pStyle[i].y;
  if(bd>.1){float be=sdEll(h-vec3(0,-.066-dj,.026),vec3(.066,.084,.070))+.003*sin(h.x*210.+sin(h.y*80.));
    be=smin(be,sdCone(h,vec3(0,-.12-dj,.06),vec3(.01,-.12-.13*bd,.06),.045,.010),.04);be=smax(be,h.y+.034-.055*smoothstep(.030,.066,m.x),.01);be=smax(be,-(cav-.007),.004);
    r=U(r,vec2(be,2.));r=U(r,vec2(sdCone(m,vec3(.004,-.046,.102),vec3(.040,-.066+.012*sm,.078),.009,.004),2.));}
  if(hs<.5){ // tied headscarf, curls escaping
    float s=sdEll(h-vec3(0,.052,-.022),vec3(.099,.093,.110))+.0025*sin(h.y*90.+h.x*40.);
    s=smax(s,-(h.y-.045+h.z*-.28+.0),.008);
    s=smin(s,sdSph(h-vec3(.0,.012,-.128),.026),.02);s=smin(s,sdCone(h,vec3(.0,.01,-.135),vec3(.045,-.085,-.165),.016,.022),.012);s=smin(s,sdCone(h,vec3(.0,.01,-.135),vec3(-.050,-.065,-.170),.016,.020),.012);
    r=U(r,vec2(s*.9,4.));
    float c=1e3;for(int k=0;k<7;k++){float a=-1.25+float(k)*.415;vec3 q=vec3(sin(a)*.080,.066-.050*abs(sin(a)),.012+cos(a)*.072);c=min(c,sdSph(h-q,.0145+.004*sin(float(k)*3.)));}
    c=smin(c,sdCone(m,vec3(.086,.01,.01),vec3(.092,-.055,.012),.016,.008),.012);r=U(r,vec2(c+.0015*sin(h.x*300.)*sin(h.y*300.),2.));
  }else if(hs>1.5){float s=sdEll(h-vec3(0,.052,-.024),vec3(.096,.096,.108))+.003*sin(atan(h.x,h.y)*26.);
    s=smax(s,(h.z-.064)*.8-(h.y-.070)*.75,.012);
    if(hs>2.5)s=smin(s,sdCone(h,vec3(0,.03,-.07),vec3(0,-.20,-.10),.085,.055),.04);else s=smax(s,-(h.y+.04),.02);r=U(r,vec2(s,2.));}
  return r;
}
vec2 pMap1(int i,vec3 w){
  vec3 p=pLocal(i,w);float S=pSize[i].x,g=pSize[i].y;
  vec3 c=pChest(i,p);
  float b=min(length(p-vec3(0,.5,0))-.75,length(c-vec3(0,1.25,0))-.70);for(int k=0;k<4;k++)b=min(b,length(p-pJ[i*8+k])-.24);
  if(pRot[i].w>.5)b=length(c-vec3(0,1.65,0))-.45;
  if(b>.25)return vec2(b*S,3.);
  vec2 r=vec2(1e3,0.);vec3 h=pHeadL(i,c);
  if(length(h)<.42)r=pHeadMap(i,h);else r=vec2(length(h)-.26,1.);r.x*=pSize[i].z;
  if(pRot[i].w>.5)return vec2(r.x*S*.85,r.y);
  r=U(r,vec2(sdCone(c,vec3(0,1.40,-.01),vec3(0,1.60-.16*max(g-1.,0.),.012),.060*mix(1.,g,.8),.054*mix(1.,g,.8)),1.));
  float hem=pSize[i].w,fem2=pStyle[i].y<-.5?1.:0.;
  float t=sdEll(c-vec3(0,1.25,0),vec3(.175*g,.215,.125*g));t=smin(t,sdEll(c-vec3(0,1.02,.012*g),vec3(.158*g,.20,.140*g)),.10);
  t=smin(t,sdCap(vec3(abs(c.x),c.yz),vec3(.05,1.375,-.01),vec3(.165-.025*fem2,1.365-.012*fem2,-.005),.056),.05);
  float fem=pStyle[i].y<-.5?1.:0.; if(fem>.5)t=smin(t,sdEll(vec3(abs(c.x),c.yz)-vec3(.072*g,1.205,.085*g),vec3(.074,.078,.066)*mix(1.,g,.8)),.05);
  float a=atan(p.x,p.z),k=clamp((.98-p.y)/max(.98-hem,.05),0.,1.2);
  float sk=length(p.xz*vec2(1.,1.12))-(.150*g+.115*k+.022*k*sin(a*8.+sin(a*3.)*1.5));sk=max(sk,abs(p.y-(hem+.98)*.5+.008*sin(a*17.))-(.98-hem)*.5);
  t=smin(t,sk*.7,.07); float body=t; t+=.004*sin(c.y*38.+c.x*22.);
  for(int s=0;s<2;s++){float sg=s==0?1.:-1.;vec3 sh=pUnchest(i,vec3(sg*(.180*mix(1.,g,.6)-.040*fem2),1.355-.012*fem2,0)),e=pJ[i*8+s*2],hd=pJ[i*8+s*2+1],fd=normalize(hd-e);
    t=smin(t,sdCone(p,sh,e,.066*mix(1.,g,.7),.058*mix(1.,g,.5))+.003*sin(p.y*60.+p.x*50.),.035);
    r=U(r,vec2(smin(sdCone(p,e,mix(e,hd,.45),.046*mix(1.,g,.6),.046*mix(1.,g,.5)),sdCone(p,mix(e,hd,.45),mix(e,hd,.97),.046*mix(1.,g,.5),.031),.02),1.));
    float cf=length(p-mix(e,hd,.10)-fd*clamp(dot(p-mix(e,hd,.10),fd),-.02,.02))-.060*mix(1.,g,.6);t=min(t,cf);
    vec3 f=dot(pHF[i*2+s],pHF[i*2+s])>.01?normalize(pHF[i*2+s]):fd;float cs=pLook[i].w;
    if(length(p-hd)<.34){vec3 n=pPalm[i*2+s];vec3 q1=normalize(cross(f,n));n=normalize(cross(q1,f));vec3 q=p-hd;q=vec3(dot(q,q1)*(s==0?-1.:1.),dot(q,f),dot(q,n))/1.06;
      float th=cs>1.99?1.:0.;float cc=th>.5?1.45:cs;
      float d=sdBox(q-vec3(0,.048,0),vec3(.042,.046,.0155),.013);
      for(int u=0;u<4;u++){float x=-.031+.0205*float(u),L=(u==0?.055:(u==3?.060:.070));vec3 A=vec3(x,.092,0),B=vec3(x*1.12,.092+L*.55*cos(cc*.8),L*.55*sin(cc*.8)),E=B+vec3(x*.05,L*.5*cos(cc*1.9),L*.5*sin(cc*1.9));d=smin(d,sdCone(q,A,B,.0115,.0105),.006);d=min(d,sdCone(q,B,E,.0105,.0085));}
      vec3 ta=vec3(.036,.028,.006),tb=th>.5?vec3(.072,.040,.004):vec3(.066,.066,.016),tc=th>.5?vec3(.118,.046,-.004):vec3(.070,.098,.022);
      d=smin(d,sdCone(q,ta,tb,.016,.0125),.014);d=smin(d,sdCone(q,tb,tc,.0125,.009),.004);r=U(r,vec2(d*1.06,1.));}
    else r=U(r,vec2(length(p-hd)-.2,1.));
    vec3 kn=pJ[i*8+4+s*2],an=pJ[i*8+5+s*2],hp=vec3(sg*.085,.90,0);
    r=U(r,vec2(smin(sdCone(p,hp,kn,.10*g,.068),sdCone(p,kn,an,.064,.042),.03),5.));
    vec3 q=p-an;q.xz=rot(sg*.28)*q.xz;float bo=smin(sdCone(q,vec3(0,-.03,-.03),vec3(0,-.045,.12),.055,.043),sdCone(q,vec3(0,-.03,-.01),vec3(0,.09,-.01),.052,.056),.03);r=U(r,vec2(max(bo,-(q.y+.092)),9.));}
  r=U(r,vec2(t*.85,3.));
  // belt, notebook, mallet
  if(pStyle[i].z>.5){float bl=max(abs(body-.010)-.008,abs(c.y-1.02+.02*sin(a*2.))-.020);r=U(r,vec2(bl*.8,10.));
    vec3 q=c-vec3(-.165*g,.93,.075*g);q.xz=rot(.7)*q.xz;q.xy=rot(.12)*q.xy;r=U(r,vec2(sdBox(q,vec3(.050,.066,.016),.006),10.));}
  return vec2(r.x*S*.9,r.y);
}
vec2 personMap(vec3 w){vec2 r=vec2(1e3,0.);for(int i=0;i<pN;i++){vec2 q=pMap1(i,w);if(q.x<r.x)r=vec2(q.x,-(20.*float(i)+q.y));}return r;}
vec3 personMat(float id,vec3 w,vec3 n,float px,out float ink){
  int k=int(-id+.5),i=k/20;k-=i*20;ink=0.;vec3 p=pLocal(i,w),c=pChest(i,p),h=pHeadL(i,c),m=vec3(abs(h.x),h.yz);int b=i*6;
  if(k==1){vec3 s=pCol[b];if(length(h)<.2){float fl=pStyle[i].w;
      if(fl>0.){float e=min(length((m.xy-vec2(.047,-.018))*vec2(1.,1.35))-.024,length((h.xy-vec2(0,-.020))*vec2(.8,1.))-.017);if(h.z>.03){if(e<0.)s=mix(s,vec3(.86,.30,.24),.55*fl);if(hash2(floor(h.xy*230.))>.86&&e<.010&&h.y<.0)s*=.80;}}
      if(pFace[i].w>.9&&h.z>.05){float x=(m.x-.033)/.0175;if(abs(x)<1.){float Y=h.y-(-.003+.0095*(1.-x*x));ink=smoothstep(.0030,.0018,abs(Y));}
}
      if(pFace[i].y>.4&&h.z>.05&&n.y>-.4){float q=length((m.xy-vec2(.012,-.052))*vec2(1.,.75));if(abs(q-.034)<.0011&&m.x>.034&&h.y>-.080&&h.y<-.034)ink=.8;}
      if(pStyle[i].y<-.5&&h.z>.05){float cy=h.y+.069+.010*pFace[i].x-pFace[i].y*(9.*h.x*h.x-.004);float hw=.027+.013*max(pFace[i].y,0.);if(length(vec2(h.x/hw,cy/(.0095+.027*pFace[i].x)))<1.)s=vec3(.74,.27,.25);}
    }return s;}
  if(k==2){float s=sin(h.x*230.+sin(h.y*90.)*1.6+h.z*60.);return s>.72?pCol[b+1]*1.6+.03:pCol[b+1];}
  if(k==3){if(pStyle[i].z>.5&&c.z>.0){float wd=c.y>1.04?.085:.150*pSize[i].y;float e=min(wd-abs(c.x),min(1.33-c.y,p.y-(pSize[i].w+.07)));if(e>0.){ink=smoothstep(.007,.004,e);
      vec2 u=vec2(c.x+.01,p.y-.80);float bx=max(abs(u.x)-.085,abs(u.y)-.055);if(abs(bx)<.0028)ink=.9;return pCol[b+3];}}
    ink=step(.94,sin(p.y*230.)*sin(p.x*190.+p.z*190.))*.3;return pCol[b+2];}
  if(k==4){vec2 u=fract(vec2(atan(h.x,h.z)*5.,h.y*32.))-.5;return length(u)<.16?vec3(.97,.93,.80):pCol[b+4];}
  if(k==5)return pCol[b+5];
  if(k==6){vec2 e=vec2(h.x-sign(h.x)*.033,h.y-.003)-pLook[i].xy*.007;float d=length(e);return d<.0044?vec3(.05,.04,.08):d<.0088?vec3(.36,.52,.34):vec3(.98,.96,.90);}
  if(k==7)return h.y<-.088-.020*pFace[i].x?vec3(.86,.38,.36):vec3(.30,.06,.10);
  if(k==8){ink=smoothstep(.0010,.0004,abs(h.x))*.9;return vec3(.98,.96,.88);}
  if(k==9)return vec3(.40,.27,.20);
  if(k==10){vec3 q=c-vec3(-.165*pSize[i].y,.93,.075*pSize[i].y);return length(q)<.10&&c.y<1.0?vec3(.93,.86,.66):vec3(.36,.22,.17);}
  return vec3(1,0,1);
}
