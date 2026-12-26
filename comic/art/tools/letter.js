// node letter.js page.json out.png   -- lays panels on the page, draws borders, balloons, captions, SFX. Text is always vector, never generated.
const fs=require('fs'),path=require('path');
const {chromium}=require(process.env.PLAYWRIGHT||(require('fs').existsSync('/opt/node-tools/node_modules/playwright')?'/opt/node-tools/node_modules/playwright':'playwright'));
(async()=>{
 const pf=path.resolve(process.argv[2]),dir=path.dirname(pf),P=JSON.parse(fs.readFileSync(pf,'utf8'));
 const [W,H]=P.size||[2064,3132];
 const mime=f=>/\.jpe?g$/i.test(f)?'jpeg':/\.webp$/i.test(f)?'webp':'png';
 const d64=f=>`data:image/${mime(f)};base64,`+fs.readFileSync(path.resolve(dir,f)).toString('base64');
 const font=(n,f,x='')=>`@font-face{font-family:${n};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(__dirname,'fonts',f)).toString('base64')});${x}}`;
 const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/\*(.+?)\*/g,'<tspan font-style="italic">$1</tspan>');
 let S='',O='',T='',defs='';
 P.panels.forEach((p,i)=>{const [x,y,w,h]=p.rect;const src=p.image?d64(p.image):null;
  if(src){const ps=p.bleedTop||0;            // px of extra art above the border, for border-crossing
   defs+=`<clipPath id="c${i}"><rect x="${x}" y="${y}" width="${w}" height="${h}"/></clipPath>`;
   const im=`x="${x}" y="${y-ps}" width="${w}" height="${h+ps}" preserveAspectRatio="${p.align||'xMidYMid'} slice"`;
   S+=`<image href="${src}" ${im} clip-path="url(#c${i})"/>`;
   if(p.breakMask){defs+=`<mask id="m${i}" maskUnits="userSpaceOnUse" x="0" y="0" width="${W}" height="${H}"><image href="${d64(p.breakMask)}" ${im}/></mask>`;
    O+=`<g mask="url(#m${i})"><image href="${src}" ${im}/></g>`;}
  }else S+=`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${p.fill||'#ddd'}"/><text x="${x+w/2}" y="${y+h/2}" text-anchor="middle" class="d" font-size="40">${esc(p.id||'')}</text>`;
  if(p.border!==0)S+=`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="#14101f" stroke-width="${p.border||7}"/>`;
  (p.text||[]).forEach(t=>{const L=t.text.split('\n'),fs_=t.size||42,lh=fs_*1.16;
   const X=x+w*t.at[0],Y=y+h*t.at[1];const n=Math.max(...L.map(l=>l.replace(/\*/g,'').length));const tw=t.width||n*fs_*.565,th=L.length*lh;
   const body=(cls,col,anch='middle',ox=0,up=true)=>L.map((l,j)=>`<text class="${cls}" x="${X+ox}" y="${Y-th/2+lh*(j+.77)}" text-anchor="${anch}" font-size="${fs_}" fill="${col}">${esc(up?l.toUpperCase():l)}</text>`).join('');
   if(t.kind==='caption'){const pw=tw+fs_*1.0,ph=th+fs_*.62;T+=`<rect x="${X-pw/2}" y="${Y-ph/2}" width="${pw}" height="${ph}" fill="${t.fill||'#fbf0cf'}" stroke="#14101f" stroke-width="4.5"/>`+body('c','#14101f');}
   else if(t.kind==='sfx'){T+=`<g transform="rotate(${t.rot||0} ${X} ${Y})">`+L.map((l,j)=>`<text class="s" x="${X}" y="${Y+j*lh}" text-anchor="middle" font-size="${fs_}" fill="${t.fill||'#ffd34d'}" stroke="#14101f" stroke-width="${fs_*.14}" paint-order="stroke" stroke-linejoin="round">${esc(l)}</text>`).join('')+'</g>';}
   else {const rx=tw/2*1.18+fs_*.75,ry=th/2*1.25+fs_*.55;const tx=x+w*t.tail[0],ty=y+h*t.tail[1];const a=Math.atan2((ty-Y)/ry,(tx-X)/rx);
     const pt=b=>[X+rx*.97*Math.cos(b),Y+ry*.97*Math.sin(b)];const g=t.kind==='whisper'?.10:.15;const [ax,ay]=pt(a-g),[bx,by]=pt(a+g);const mx=(X+tx)/2+(ty-Y)*.10,my=(Y+ty)/2-(tx-X)*.10;
     const sq=(b)=>{const c=Math.cos(b),s=Math.sin(b),k=Math.pow(Math.pow(Math.abs(c),2.5)+Math.pow(Math.abs(s),2.5),-1/2.5);return[X+rx*c*k,Y+ry*s*k]};
     let e='';for(let q=0;q<=72;q++){const b=q/72*2*Math.PI;let r=sq(b);if(t.kind==='shout'){const f=q%2?1.16:.98;r=[X+(r[0]-X)*f,Y+(r[1]-Y)*f];}e+=(q?'L':'M')+r[0].toFixed(1)+' '+r[1].toFixed(1);}
     const f=t.fill||'#fffdf6';const ds=t.kind==='whisper'?'stroke-dasharray="14 10"':'';
     const tail=`M${ax} ${ay}Q${mx} ${my} ${tx} ${ty}Q${mx} ${my} ${bx} ${by}Z`;
     T+=`<path d="${e}Z" fill="${f}" stroke="#14101f" stroke-width="10" ${ds}/><path d="${tail}" fill="${f}" stroke="#14101f" stroke-width="10" stroke-linejoin="round"/><path d="${e}Z" fill="${f}"/><path d="${tail}" fill="${f}"/>`+body('d','#14101f');}
  });});
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><defs>${defs}</defs><rect width="${W}" height="${H}" fill="${P.paper||'#fdfaf1'}"/>${S}${O}${T}${P.folio?`<text class="c" x="${W-84}" y="${H-30}" text-anchor="end" font-size="30" fill="#14101f">${P.folio}</text>`:''}</svg>`;
 const html=`<style>*{margin:0}${font('D','comic-neue-latin-700-normal.woff2')}${font('D','comic-neue-latin-700-italic.woff2','font-style:italic;')}${font('S','bangers-latin-400-normal.woff2')}.d,.c{font-family:D;font-weight:700}.c{font-style:italic}.s{font-family:S;letter-spacing:.04em}</style>${svg}`;
 const exe=['/opt/pw-browsers/chromium/chrome-linux/chrome','/usr/bin/google-chrome','C:/Program Files/Google/Chrome/Application/chrome.exe'].find(f=>fs.existsSync(f));
 const b=await chromium.launch({executablePath:process.env.CHROME||exe,args:['--no-sandbox']});const pg=await b.newPage({viewport:{width:W,height:H}});
 await pg.setContent(html,{waitUntil:'load'});await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(400);
 await pg.screenshot({path:process.argv[3]});await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
