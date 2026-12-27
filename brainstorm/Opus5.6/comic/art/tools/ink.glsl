// ink + flat colour pass
uniform sampler2D g0,g1,g2; uniform vec2 uRes; uniform float uLine; uniform vec3 uInk,uShade,uLit,uFog; uniform vec4 uFogR; uniform vec4 uTone; uniform float uHatch; uniform vec3 uRim;
uniform float uSc,uMask; uniform vec2 uMaskR;
out vec4 C;
vec4 T(sampler2D s,vec2 p){return texelFetch(s,ivec2(clamp(p,vec2(0),uRes-1.)),0);}
void main(){
  vec2 P=gl_FragCoord.xy; vec2 q=P/uSc;
  vec2 wob=vec2(noise2(q*.045),noise2(q*.045+50.))-.5; vec2 wf=vec2(noise2(q*.21+9.),noise2(q*.21+70.))-.5;
  vec2 X=P+(wob*2.4+wf*.7)*uSc;
  vec4 a=T(g0,X),b=T(g1,X),c=T(g2,X);
  float w=uLine*uSc*(.65+.8*noise2(q*.018+3.));
  float eS=0.,eC=0.;
  // silhouettes (id or depth jump) draw heavy; creases draw fine
  for(int i=0;i<16;i++){float an=float(i)*.392699;vec2 d=vec2(cos(an),sin(an));
    vec4 A=T(g0,X+d*w),B=T(g1,X+d*w);
    float dz=(A.w-a.w)/max(min(A.w,a.w),1e-3);
    float thr=.035+.10*(1.-clamp(c.a,0.,1.));
    bool idj=abs(B.x-b.x)>.5;
    if(abs(dz)>thr) eS+=1.; else if(idj) eS+=.8;
    vec4 A2=T(g0,X+d*w*.55);vec2 dd=d*w*.55;vec4 A3=T(g0,X-dd);
    if(A2.w<1e4&&a.w<1e4&&A3.w<1e4){float nd=1.-dot(A2.xyz,A3.xyz);if(nd>.55)eC+=1.;}
  }
  float line=max(smoothstep(1.2,3.6,eS),smoothstep(3.,7.,eC)*.85);
  float fogt=smoothstep(uFogR.x,uFogR.y,a.w)*uFogR.z; if(a.w>1e4)fogt=0.;
  line=max(line,b.w*(1.-fogt*.6));
  if(uMask>.5){float m=b.x>uMaskR.x&&b.x<uMaskR.y?1.:0.;for(int i=0;i<16;i++){float an=float(i)*.392699;float bx=T(g1,X+vec2(cos(an),sin(an))*w).x;if(bx>uMaskR.x&&bx<uMaskR.y)m=1.;}C=vec4(vec3(m),1.);return;}
  float tone=b.y; float ao=b.z; vec3 col=c.rgb;
  if(a.w<1e4){
    float L=tone*(.55+.45*ao);
    float lit=smoothstep(uTone.x-.015,uTone.x+.015,L+(noise2(q*.05)-.5)*.02);
    float mid=smoothstep(uTone.y-.015,uTone.y+.015,L+(noise2(q*.05)-.5)*.02);
    vec3 sh=c.rgb*uShade; vec3 li=c.rgb*uLit;
    vec3 deep=sh*mix(vec3(.62,.60,.72),vec3(1.),smoothstep(.30,.36,ao));
    col=mix(deep,mix(mix(sh,li,.55),li,mid),lit);
    // hatching: feathered strokes near the terminator and in crevices
    float k=(1.-lit)*uHatch;
    vec2 hq=q+wob*7.; float s1=abs(fract((hq.x+hq.y*.85)*.105)-.5)*2.; float s2=abs(fract((hq.x-hq.y*1.1)*.10)-.5)*2.;
    float wd=.12+.26*clamp(1.-ao,0.,1.)+.10*clamp(-tone*2.,0.,1.);
    float brk=step(.30,noise2(vec2((hq.x+hq.y*.85)*.105,(hq.x-hq.y)*.012)));
    float h1=smoothstep(wd+.10,wd-.02,s1)*brk; float h2=smoothstep(wd*.7+.1,wd*.7-.02,s2)*step(ao,.42);
    line=max(line,max(h1,h2)*k*.80*(1.-fogt));
    // feather beyond the shadow edge
    float fe=smoothstep(uTone.y,uTone.x,L)*lit; line=max(line,smoothstep(.30*fe+.06,.30*fe-.04,s1)*step(.03,fe)*step(ao*.55+.45,.86)*uHatch*.55*(1.-fogt));
    // rim light
    float rim=smoothstep(.62,.72,1.-c.a)*step(.01,tone); col=mix(col,uRim,rim*uTone.z);
    col=mix(col,uFog,floor(fogt*7.+.5)/7.);
  }
  vec3 inkc=mix(uInk,uFog*.55,fogt*.75);
  col=mix(col,inkc,clamp(line,0.,1.));
  col*=1.+(noise2(q*1.3)-.5)*.035+(noise2(q*.05)-.5)*.03;
  C=vec4(pow(clamp(col,0.,1.),vec3(1.)),1.);
}
