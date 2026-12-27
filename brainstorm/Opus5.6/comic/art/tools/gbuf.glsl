// needs: vec2 map(vec3), vec3 sceneMat(id,p,n,px,out ink), vec4 sky(rd, uv, out id)
layout(location=0) out vec4 o0; layout(location=1) out vec4 o1; layout(location=2) out vec4 o2;
vec3 nrm(vec3 p,float e){vec2 k=vec2(1,-1);return normalize(k.xyy*map(p+k.xyy*e).x+k.yyx*map(p+k.yyx*e).x+k.yxy*map(p+k.yxy*e).x+k.xxx*map(p+k.xxx*e).x);}
float shadow(vec3 ro,vec3 rd,float mt,float mx){float t=mt;for(int i=0;i<70;i++){float h=map(ro+rd*t).x;if(h<.0006*(1.+t*.05))return 0.;t+=clamp(h,.004,mx*.08);if(t>mx)break;}return 1.;}
void main(){
  vec2 uv=(gl_FragCoord.xy-.5*uRes)/uRes.y;
  vec3 f=normalize(uTgt-uCam),r=normalize(cross(f,vec3(0,1,0))),u=cross(r,f);
  float cr=cos(uRoll),sr=sin(uRoll);vec2 v=mat2(cr,-sr,sr,cr)*uv;
  float fl=1./tan(uFov*.5*3.14159/180.)*.5;
  vec3 rd=normalize(f*fl+r*v.x+u*v.y);
  float px=1./(uRes.y*fl);
  float t=uNear;vec2 h;bool hit=false;
  for(int i=0;i<STEPS;i++){h=map(uCam+rd*t);if(h.x<px*t*.35){hit=true;break;}t+=h.x*uStep;if(t>uFar)break;}
  if(!hit&&t<uFar&&h.x<px*t*4.)hit=true;
  if(!hit){float id;vec4 s=sky(rd,uv,id);o0=vec4(0,0,0,1e5);o1=vec4(id,1.,1.,s.a);o2=vec4(s.rgb,0.);return;}
  vec3 p=uCam+rd*t;float e=max(px*t*.8,.0004);vec3 n=nrm(p,e);
  float dif=dot(n,uSun);float sh=dif>0.?shadow(p+n*e*3.,uSun,e*4.,uShMax):0.;
  float s=uAO;float ao=clamp(map(p+n*s).x/s*.6+map(p+n*s*3.).x/(s*3.)*.4,0.,1.);
  float ink;vec3 al=h.y<-.5?personMat(h.y,p,n,px*t,ink):h.y<20.?charMat(h.y,p,n,px*t,ink):sceneMat(h.y,p,n,px*t,ink);
  o0=vec4(n,t);o1=vec4(h.y,dif*sh,ao,ink);o2=vec4(al,dot(n,-rd));
}
