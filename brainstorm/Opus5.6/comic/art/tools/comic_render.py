#!/usr/bin/env python3
"""Turn a chapter's panels.md into pictures and lettered pages. Standard library only.

  comic_render.py check  <panels.md>                    list missing fields
  comic_render.py prompt <panels.md> <panel id>         print the full prompt and reference images
  comic_render.py draw   <panels.md> [--only ID ...] [--preview]   THE NORMAL ROUTE: draw scenes/<panel id>.js in code, free
  comic_render.py render <panels.md> [--only ID ...] [--takes 3] [--size 2K] [--max-usd 5] [--dry-run]   paid image service, not in use
  comic_render.py page   <panels.md> <page no>          write art/page-NN.json, then the lettered page

Key: header value comes from GEMINI_API_KEY, or a placeholder if the key is stored as a network secret.
"""
import argparse,base64,json,os,re,subprocess,sys,time,urllib.error,urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
ART=Path(__file__).resolve().parent.parent
MODEL='gemini-nano-banana-3'; URL='https://generativelanguage.googleapis.com/v1beta/interactions'
PRICE={'1K':.0336,'2K':.0504,'4K':.113}   # USD per image, Dec 2026, standard tier; excludes small input cost
NEED=['Layout','Shot','Who','Refs','Wearing and carrying','Place','Light','Colour','Must show','Must not show','Border','Room for text','Text']
SEND=['Shot','Who','Wearing and carrying','Place','Light','Colour','Must show']
RATIOS={'21:9':21/9,'16:9':16/9,'3:2':1.5,'4:3':4/3,'5:4':1.25,'1:1':1,'4:5':.8,'3:4':.75,'2:3':2/3,'9:16':9/16}
PAGE_W,H,MARGIN,GUT=2064,3132,84,24

def parse(f):
    out={};cur=None;field=None
    for line in Path(f).read_text(encoding='utf-8').splitlines():
        m=re.match(r'###\s+(\S+\d+\.\d+)\b',line)
        if m: cur=out.setdefault(m[1],{});field=None;continue
        if cur is None: continue
        m=re.match(r'-\s+\*\*(.+?):\*\*\s*(.*)',line)
        if m: field=m[1];cur[field]=m[2].strip();continue
        if line.startswith('#') or line.startswith('---'): cur=None if line.startswith('#') else cur;field=None;continue
        if field and line.strip(): cur[field]+='\n'+line.strip()
    return out

def rects(name):
    W=2*PAGE_W if name.startswith('spread') else PAGE_W
    rows=json.loads((ART/'layouts.json').read_text(encoding='utf-8'))[name]; R=[];y=MARGIN
    hh=H-2*MARGIN-GUT*(len(rows)-1);ht=sum(r[0] for r in rows)
    for h,ws in rows:
        x=MARGIN;ph=round(hh*h/ht);ww=W-2*MARGIN-GUT*(len(ws)-1)
        for w in ws: pw=round(ww*w/sum(ws));R.append([x,y,pw,ph]);x+=pw+GUT
        y+=ph+GUT
    return R

def slot(p):
    m=re.match(r'([\w-]+),?\s*slot\s*(\d+)',p.get('Layout',''))
    if not m: raise SystemExit('Layout must read like "wide-pair-big, slot 2"')
    return rects(m[1])[int(m[2])-1]

def compile_prompt(p):
    refs=[];blocks=[];text=' '.join(p.get(k,'') for k in SEND).lower()
    for c in [x.strip().lower() for x in re.split(r'[,;]',p.get('Refs','')) if x.strip() and x.strip().lower()!='none']:
        d=ART/'characters'/c
        if not d.is_dir(): raise SystemExit(f'No character folder {d}. Make block.txt, refs.json and reference images first.')
        cfg=json.loads((d/'refs.json').read_text(encoding='utf-8'));pick=list(cfg['always'])
        for pat,fs in cfg.get('if',{}).items():
            if re.search(pat,text): pick+=fs
        pick=list(dict.fromkeys(pick))[:cfg.get('max',4)];n=len(refs)
        refs+=[d/f for f in pick]
        blocks.append((d/'block.txt').read_text(encoding='utf-8').strip()+f"\nImages {n+1} to {n+len(pick)} show this character. Keep face, hair, clothes and props exactly as in those images. Take pose, camera and lighting from this text, not from the images.")
    x,y,w,h=slot(p); r=min(RATIOS,key=lambda k:abs(RATIOS[k]-w/h))
    body='\n'.join(f'{k.upper()}: {p[k]}' for k in SEND if p.get(k))
    t=f"Draw ONE comic panel as a single full-frame picture.\n\n{(ART/'style-block.txt').read_text(encoding='utf-8').strip()}\n\n"+'\n\n'.join(blocks)+f"\n\nTHIS PANEL\n{body}\nKEEP CLEAR for lettering, simple background only: {p.get('Room for text','top edge')}\nMUST NOT APPEAR: {p.get('Must not show','')}"
    return t,refs,r

def call(prompt,refs,ratio,size):
    b=[{'type':'text','text':prompt}]+[{'type':'image','mime_type':'image/png','data':base64.b64encode(f.read_bytes()).decode()} for f in refs]
    req=urllib.request.Request(URL,json.dumps({'model':MODEL,'input':b,'response_format':{'type':'image','mime_type':'image/png','aspect_ratio':ratio,'image_size':size}}).encode(),
        {'Content-Type':'application/json','Api-Revision':'2026-05-20','x-goog-api-key':os.environ.get('GEMINI_API_KEY','stored-as-network-secret')})
    for i in range(4):
        try:
            with urllib.request.urlopen(req,timeout=300) as r: j=json.load(r)
            break
        except urllib.error.HTTPError as e:
            msg=e.read().decode(errors='replace')[:600]
            if e.code in (429,500,503) and i<3: time.sleep(8*2**i);continue
            raise SystemExit(f'Image service refused ({e.code}): {msg}')
    for s in j.get('steps',[]):
        if s.get('type')=='model_output':
            for c in s.get('content',[]):
                if c.get('type')=='image': return base64.b64decode(c['data'])
    raise RuntimeError('No image came back (often a content filter): '+json.dumps(j)[:400])

def main():
    a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);a.add_argument('cmd',choices=['check','prompt','draw','render','page']);a.add_argument('file');a.add_argument('id',nargs='?')
    a.add_argument('--only',nargs='*');a.add_argument('--takes',type=int,default=3);a.add_argument('--size',default='2K',choices=PRICE);a.add_argument('--max-usd',type=float,default=5);a.add_argument('--dry-run',action='store_true');a.add_argument('--preview',action='store_true')
    o=a.parse_args();P=parse(o.file);art=Path(o.file).resolve().parent/'art'
    if not P: raise SystemExit('No panels found. Headings must look like "### 07.01.1".')
    if o.cmd=='check':
        bad=0
        for k,p in P.items():
            miss=[n for n in NEED if not p.get(n)]
            if miss: bad+=1;print(k,'missing:',', '.join(miss))
            else: compile_prompt(p)
        print(f'{len(P)} panels, {bad} incomplete');sys.exit(bool(bad))
    if o.cmd=='prompt':
        t,r,ra=compile_prompt(P[o.id]);print(t);print('\nREFERENCES:');[print(' ',f.relative_to(ART)) for f in r];print('ASPECT:',ra);return
    art.mkdir(exist_ok=True)
    if o.cmd=='draw':
        todo=[]
        for k,p in P.items():
            sc=art.parent/'scenes'/f'{k}.js'
            if o.only and k not in o.only: continue
            if not sc.exists(): print(k,'has no scene yet:',sc);continue
            out=(art/'preview'/f'{k}.png') if o.preview else art/f'{k}.png';out.parent.mkdir(exist_ok=True)
            if out.exists() and out.stat().st_mtime>sc.stat().st_mtime and not o.only: continue
            m=re.search(r'\bw:\s*(\d+),\s*h:\s*(\d+)',sc.read_text(encoding='utf-8'));x,y,w,h=slot(p);sw,sh=int(m[1]),int(m[2])
            if abs(sw/sh/(w/h)-1)>.03: print(f'{k}: scene is {sw}x{sh} but the slot is {w}x{h}, so it will be cropped')
            todo.append((k,sc,out,round(w/sw*(.45 if o.preview else 1.2),3)))
        def run(j):
            r=subprocess.run(['node',str(ART/'tools/render3d.js'),str(j[1]),str(j[2]),str(j[3])],capture_output=True,text=True);print(j[0],'ok' if r.returncode==0 and 'ERR' not in r.stdout else 'FAILED '+(r.stdout+r.stderr)[-900:],flush=True)
        with ThreadPoolExecutor(2) as ex: list(ex.map(run,todo))
        return
    if o.cmd=='render':
        jobs=[(k,t) for k in P if not o.only or k in o.only for t in range(1,o.takes+1) if not (art/f'{k}.png').exists() and not (art/'takes'/f'{k}_t{t}.png').exists()]
        cost=len(jobs)*PRICE[o.size];print(f'{len(jobs)} images at {o.size}, about ${cost:.2f}')
        if o.dry_run: return
        if cost>o.max_usd: raise SystemExit(f'Over the ${o.max_usd:.2f} limit. Render fewer panels or raise --max-usd.')
        (art/'takes').mkdir(exist_ok=True)
        for k,t in jobs:
            pr,r,ra=compile_prompt(P[k])
            try: data=call(pr,r,ra,o.size)
            except RuntimeError as e: print(k,'FAILED',e);continue
            (art/'takes'/f'{k}_t{t}.png').write_bytes(data)
            with open(art/'render-log.jsonl','a',encoding='utf-8') as f: f.write(json.dumps({'panel':k,'take':t,'model':MODEL,'size':o.size,'usd':PRICE[o.size],'time':time.strftime('%F %T'),'prompt':pr})+'\n')
            print('ok',k,t)
        print('Now look at every take against the checklist in panel-format.md, and copy the winner to art/<panel id>.png')
    if o.cmd=='page':
        n=int(o.id);pg=art/f'page-{n:02d}.json';ks=[k for k in P if int(k.split('.')[-2])==n]
        if not ks: raise SystemExit(f'No panels for page {n}')
        if not pg.exists():
            ps=[]
            for k in ks:
                q={'id':k,'rect':slot(P[k])};im=art/f'{k}.png'
                if im.exists(): q['image']=im.name
                tx=[]
                for i,l in enumerate(x for x in P[k].get('Text','').split('\n') if ':' in x):
                    who,s=l.split(':',1);kind='caption' if who.upper().startswith('CAPTION') else 'sfx' if who.upper().startswith('SFX') else 'speech'
                    words=s.strip().split();lines=[''];lim=max(14,int(len(s)**.5*1.9))
                    for w in words: lines=lines[:-1]+[(lines[-1]+' '+w).strip()] if len(lines[-1])+len(w)<lim else lines+[w]
                    z={'kind':kind,'text':'\n'.join(lines),'at':[.28 if i%2==0 else .70,min(.14+.17*i,.88)]}
                    if kind=='speech': z['tail']=[.5,.5]
                    tx.append(z)
                q['text']=tx;ps.append(q)
            pg.write_text(json.dumps({'size':[2*PAGE_W if P[ks[0]]['Layout'].startswith('spread') else PAGE_W,H],'folio':str(n),'panels':ps},indent=1,ensure_ascii=False));print('wrote',pg,'- first guess at balloon places; look, then edit "at" and "tail"')
        subprocess.run(['node',str(ART/'tools/letter.js'),str(pg),str(art/f'page-{n:02d}.png')],check=True);print('wrote',art/f'page-{n:02d}.png')
main()
