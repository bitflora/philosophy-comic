from PIL import Image,ImageDraw,ImageFont,ImageFilter
import json,os,glob,shutil
B=os.path.expanduser('~/mnt/philosophy-comic/');T=B+'art-trials/';O=B+'comic/art/local-models/round7/';os.makedirs(O+'full',exist_ok=True)
C=json.load(open(T+'round7c/boxes.json'));pick=dict(gate=3,lens=3,crack=2,wheel=3,crowd=1);F={}
for k,(p,b,_,_) in C.items():
    im=Image.open(T+p+'.png').convert('RGB');w=b[2]-b[0];h=b[3]-b[1]
    n=Image.open(f'{T}round7c/{k}_s{pick[k]}.png').convert('RGB').resize((w,h),Image.LANCZOS)
    m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rectangle((12,12,w-13,h-13),fill=255);m=m.filter(ImageFilter.GaussianBlur(5))
    im.paste(n,b[:2],m);F[k]=im;im.save(f'{O}panel-{k}.png')
for k,p in dict(cave='round7b/p01-cave_s2',face='round7b/p02-stone-face_s3',apart='round7b/p28-pulls-apart_s4',horizon='round7b/p32-horizon_s2').items():
    F[k]=Image.open(T+p+'.png').convert('RGB');F[k].save(f'{O}panel-{k}.png')
f=[x for x in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Sans-Bold.' in x or 'Sans-Bold' in x][0];G=ImageFont.truetype(f,24)
im=Image.new('RGB',(2000,4400),'white');d=ImageDraw.Draw(im);y=20
rows=[[('cave',632,'Page 1'),('face',1316,'Pages 2-3: two days across the waste')],
[('gate',974,'Page 5: no metal, no gate'),('lens',974,'Page 7: "This is Alcibiades?"')],
[('crack',974,'The tour: only Al looks at the crack'),('wheel',974,'Page 20: "They all do." The wheel of governments')],
[('crowd',632,'Page 25: he holds the city together'),('apart',1316,'Pages 28-29: the city pulls apart')],
[('horizon',1960,'Page 32: the new cities')]]
for r in rows:
    x=20;H=0
    for k,w,c in r:
        p=F[k];h=w*p.height//p.width;im.paste(p.resize((w,h),Image.LANCZOS),(x,y));d.text((x+2,y+h+4),c,fill='black',font=G);x+=w+12;H=max(H,h)
    y+=H+46
im.crop((0,0,2000,y)).save(O+'chapter-1-panels.jpg',quality=88)
for r in ('round7','round7b','round7c'):
    for p in glob.glob(T+r+'/*_s*.png'): shutil.copy(p,O+'full/')
for j in ('round7.json','round7b.json','round7c.json'): shutil.copy(B+'local-models/'+j,B+'comic/art/local-models/'+j)
print(len(os.listdir(O+'full')),y)
