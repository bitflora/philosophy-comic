// node render3d.js scene.js out.png [scale]   -- renders one posed 3D-ink panel in headless Chrome
const fs=require('fs'),path=require('path');
const {chromium}=require(process.env.PLAYWRIGHT||(require('fs').existsSync('/opt/node-tools/node_modules/playwright')?'/opt/node-tools/node_modules/playwright':'playwright'));
const D=__dirname,rd=f=>fs.readFileSync(path.join(D,f),'utf8');
(async()=>{
 const S=require(path.resolve(process.argv[2])),out=process.argv[3],k=+(process.argv[4]||1);
 const list=Array.isArray(S)?S:[S];
 const exe=['/opt/pw-browsers/chromium/chrome-linux/chrome','/usr/bin/google-chrome','C:/Program Files/Google/Chrome/Application/chrome.exe'].find(f=>fs.existsSync(f));
 const b=await chromium.launch({executablePath:process.env.CHROME||exe,args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const pg=await b.newPage();pg.on('console',m=>console.log(m.text()));pg.on('pageerror',e=>console.log('ERR',e.message));
 for(let i=0;i<list.length;i++){const s=list[i],t0=Date.now();
  const url=await pg.evaluate(run,{s,k,lib:rd('lib.glsl'),ch:rd('wanderer.glsl')+rd('person.glsl'),gb:rd('gbuf.glsl'),ink:rd('ink.glsl')});
  const o=list.length>1?out.replace('.png',`_${s.name||i}.png`):out;
  fs.writeFileSync(o,Buffer.from(url[0].split(',')[1],'base64'));if(url[1])fs.writeFileSync(o.replace('.png','.mask.png'),Buffer.from(url[1].split(',')[1],'base64'));console.log(o,(Date.now()-t0)/1000+'s');}
 await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
function run({s,k,lib,ch,gb,ink}){
 const W=Math.round(s.w*k),H=Math.round(s.h*k);const cv=document.createElement('canvas');cv.width=W;cv.height=H;
 const g=cv.getContext('webgl2',{preserveDrawingBuffer:true});g.getExtension('EXT_color_buffer_float');
 const v3=a=>`vec3(${a.map(x=>(+x).toFixed(5)).join(',')})`;
 const d={skin:[.72,.47,.33],hair:[.09,.08,.12],pon:[.62,.64,.68],stripe:[.74,.24,.20],cowl:[.93,.72,.30],tro:[.20,.24,.42],...(s.wanderer||{})};
 const head=`#version 300 es\nprecision highp float;precision highp int;precision highp sampler2D;\n`;
 const vs=`#version 300 es\nin vec2 a;void main(){gl_Position=vec4(a,0,1);}`;
 const cst=`#define STEPS ${s.steps||160}\nuniform vec2 uRes;uniform vec3 uCam,uTgt,uSun;uniform float uFov,uRoll,uNear,uFar,uStep,uShMax,uAO;
 const vec3 uSkin=${v3(d.skin)},uHair=${v3(d.hair)},uPon=${v3(d.pon)},uCowl=${v3(d.cowl)},uTro=${v3(d.tro)},uStripe=${v3(d.stripe)};\n`;
 const mk=(f)=>{const p=g.createProgram();for(const[t,c]of[[g.VERTEX_SHADER,vs],[g.FRAGMENT_SHADER,f]]){const x=g.createShader(t);g.shaderSource(x,c);g.compileShader(x);
   if(!g.getShaderParameter(x,g.COMPILE_STATUS)){const l=g.getShaderInfoLog(x);const ln=c.split('\n');const m=(l.match(/0:(\d+)/)||[])[1];throw new Error(l+'\n>>'+ln[m-1]);}g.attachShader(p,x);}
   g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw new Error(g.getProgramInfoLog(p));return p;};
 const P1=mk(head+cst+lib+ch+s.glsl+gb),P2=mk(head+lib+ink);
 const bf=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,bf);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);
 const fb=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,fb);const tx=[];
 for(let i=0;i<3;i++){const t=g.createTexture();g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,t);g.texStorage2D(g.TEXTURE_2D,1,g.RGBA32F,W,H);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.NEAREST);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.NEAREST);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0+i,g.TEXTURE_2D,t,0);tx.push(t);}
 g.drawBuffers([0,1,2].map(i=>g.COLOR_ATTACHMENT0+i));
 const nz=v=>{const l=Math.hypot(...v);return v.map(x=>x/l)};
 const set=(p,o)=>{g.useProgram(p);for(const n in o){const l=g.getUniformLocation(p,n);if(!l)continue;const v=o[n];
   if(typeof v==='number')g.uniform1f(l,v);else if(n==='uJ'||n==='uPalm'||n==='uPole'||n==='uHF')g.uniform3fv(l,v.flat());else g['uniform'+v.length+'fv'](l,v);}
   const l=g.getAttribLocation(p,'a');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);};
 const po=s.pose||{};
 const J={elbL:[.30,1.15,.02],handL:[.34,.90,.10],elbR:[-.30,1.15,.02],handR:[-.33,.90,.10],kneeL:[.135,.50,.04],ankL:[.185,.10,0],kneeR:[-.135,.50,.04],ankR:[-.185,.10,0],...(po.joints||{})};
 // gripL: the left hand closes round the pole; the pole is placed to fit the fist
 const hf=[[0,0,0],[0,0,0]];if(po.handDirL)hf[0]=po.handDirL;if(po.handDirR)hf[1]=po.handDirR;
 if(po.gripL){const f=nz(po.gripL.dir||[0,0,1]),n=nz(po.gripL.palm||[-1,0,0]),d=nz(po.gripL.pole||[0,1,0]),h=J.handL;hf[0]=f;po.palmL=n;const c=h.map((x,i)=>x+f[i]*.082+n[i]*.031),a=(c[1]-(po.gripL.foot||0))/(d[1]||1),b=c.map((x,i)=>x-d[i]*(po.gripL.back!=null?po.gripL.back:a));po.pole=[b,b.map((x,i)=>x+d[i]*(po.gripL.len||2.2))];}
 set(P1,{uHF:hf,uRes:[W,H],uCam:s.cam,uTgt:s.tgt,uSun:nz(s.sun||[.5,.7,.5]),uFov:s.fov||35,uRoll:s.roll||0,uNear:s.near||.05,uFar:s.far||60,uStep:s.step||.9,uShMax:s.shMax||6,uAO:s.ao||.03,
  uJ:['elbL','handL','elbR','handR','kneeL','ankL','kneeR','ankR'].map(n=>J[n]),uPalm:[po.palmL||[-1,0,0],po.palmR||[1,0,0]],uHead:po.head||[0,0,0],
  uOpt:[po.gogglesUp?1:0,po.wind||0,po.patches||0,po.curl==null?.35:po.curl],uCh:[...(po.pos||[0,0,0]),po.yaw||0],uPole:po.pole||[[.42,0,.2],[.42,2.2,.12]],uPoleOn:po.pole===null?0:1,uMouth:[po.mouth||0,po.smile||0,0,po.hem||0]});
 // other people: s.people=[{...}] ; see characters/<name>/figure.json for a named one
 const Q=s.people||[],D8=['elbL','handL','elbR','handR','kneeL','ankL','kneeR','ankR'],z3=[0,0,0];
 const dj={elbL:[.30,1.12,.0],handL:[.33,.87,.10],elbR:[-.30,1.12,.0],handR:[-.33,.87,.10],kneeL:[.12,.50,.04],ankL:[.14,.10,0],kneeR:[-.12,.50,.04],ankR:[-.14,.10,0]};
 const A=(n,f,m)=>{const v=[];for(let i=0;i<4;i++)v.push(...(Q[i]?f(Q[i]):Array(m).fill(0)));return[n,v,m]};
 const cs=['skin','hair','cloth','apron','headwear','legs'],dc={skin:[.80,.56,.42],hair:[.24,.14,.12],cloth:[.86,.78,.62],apron:[.6,.4,.3],headwear:[.4,.6,.4],legs:[.4,.3,.35]};
 for(const[n,v,m]of[A('pJ',q=>D8.flatMap(j=>(q.joints||{})[j]||dj[j]),24),A('pPos',q=>[...(q.pos||z3),q.yaw||0],4),A('pRot',q=>[q.pitch||0,q.roll||0,q.lean||0,q.headOnly?1:0],4),
   A('pSize',q=>[q.height||1,q.girth||1,q.headScale||1.06,q.hem==null?.45:q.hem],4),A('pHead',q=>q.head||z3,3),A('pFace',q=>[q.mouth||0,q.smile||0,q.brow||0,q.lids==null?.25:q.lids],4),
   A('pLook',q=>[...(q.gaze||[0,0]),q.browRaise||0,q.curl==null?.35:q.curl],4),A('pStyle',q=>[{scarf:0,bald:1,short:2,long:3}[q.hairStyle||'short'],q.bust?-1:(q.beard||0),q.apronOn?1:0,q.flush||0],4),
   A('pPalm',q=>[...(q.palmL||[-1,0,0]),...(q.palmR||[1,0,0])],6),A('pHF',q=>[...(q.handDirL||z3),...(q.handDirR||z3)],6),A('pCol',q=>cs.flatMap(c=>(q.colours||{})[c]||dc[c]),18)]){
   const l=g.getUniformLocation(P1,n);if(l)g['uniform'+(m===4?4:3)+'fv'](l,v);}
 const ln=g.getUniformLocation(P1,'pN');if(ln)g.uniform1i(ln,Q.length);
 const fc=po.face||{};const lf=g.getUniformLocation(P1,'uFace');if(lf)g.uniform4f(lf,fc.brow||0,fc.browRaise||0,fc.lids==null?.35:fc.lids,fc.gazeX||0);
 const lt=g.getUniformLocation(P1,'uTilt');if(lt)g.uniform2f(lt,po.pitch||0,po.roll||0);
 g.viewport(0,0,W,H);g.enable(g.SCISSOR_TEST);const TS=160,px=new Float32Array(4);
 for(let y=0;y<H;y+=TS)for(let x=0;x<W;x+=TS){g.scissor(x,y,TS,TS);g.drawArrays(g.TRIANGLES,0,3);g.readPixels(x,y,1,1,g.RGBA,g.FLOAT,px);}
 g.disable(g.SCISSOR_TEST);g.bindFramebuffer(g.FRAMEBUFFER,null);
 const L={line:2.2,ink:[.07,.06,.12],shade:[.48,.44,.66],lit:[1.04,1.0,.94],fog:[.95,.85,.7],fogR:[1e3,2e3,0,0],tone:[.12,.42,0,0],hatch:1,rim:[1,1,1],...(s.look||{})};
 set(P2,{uRes:[W,H],uLine:L.line,uSc:k*(s.inkScale||1),uInk:L.ink,uShade:L.shade,uLit:L.lit,uFog:L.fog,uFogR:[...L.fogR,0,0,0].slice(0,4),uTone:[...L.tone,0,0,0].slice(0,4),uHatch:L.hatch,uRim:L.rim});
 for(let i=0;i<3;i++)g.uniform1i(g.getUniformLocation(P2,'g'+i),i);
 g.drawArrays(g.TRIANGLES,0,3);const u=[cv.toDataURL('image/png')];if(s.mask){g.uniform1f(g.getUniformLocation(P2,'uMask'),1);g.uniform2fv(g.getUniformLocation(P2,'uMaskR'),s.mask===true||s.mask==='wanderer'?[.5,20]:[-20*(s.mask|0)-20,-20*(s.mask|0)-.5]);g.drawArrays(g.TRIANGLES,0,3);u.push(cv.toDataURL('image/png'));}g.getExtension('WEBGL_lose_context').loseContext();return u;
}
