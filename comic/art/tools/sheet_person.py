"""Design sheet for a person made with person.glsl. python3 sheet_person.py <render prefix> <figure.json> <out.png> NAME note..."""
import sys,json
from PIL import Image,ImageDraw,ImageFont
pre,fig,out,name,*notes=sys.argv[1:]; ink=(20,16,31); im=Image.new('RGB',(2100,1700),(247,238,214)); d=ImageDraw.Draw(im)
F=lambda s,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
d.text((50,30),name,font=F(60),fill=ink)
def put(n,x,y,h):
    a=Image.open(f'{pre}_{n}.png').convert('RGB');m=Image.open(f'{pre}_{n}.mask.png').convert('L');s=(round(a.width*h/a.height),h);im.paste(a.resize(s,3),(x,y),m.resize(s,3));return s
for i,n in enumerate(['front','tq','side','back']): put(n,20+i*390,90,860)
for i,n in enumerate(['grin','laugh','shock','sly','fond','cross']):
    x=50+i*338; d.rectangle([x,1010,x+318,1328],fill=(214,226,220)); put(n,x,1010,318); d.rectangle([x,1010,x+318,1328],outline=ink,width=5); d.text((x+159,1352),n,font=F(24),fill=ink,anchor='mm')
for i,t in enumerate(notes): d.text((1690,130+i*62),'• '+t,font=F(23,False),fill=ink)
for i,(k,c) in enumerate(json.load(open(fig))['colours'].items()):
    c=tuple(round(v*255) for v in c); x=50+i*338; d.rectangle([x,1410,x+318,1520],fill=c,outline=ink,width=4); d.text((x,1530),k,font=F(22),fill=ink); d.text((x,1560),'#%02X%02X%02X'%c,font=F(20,False),fill=ink)
d.text((50,1630),'Proposal, drawn in code. Expressions are numbers in tools/scenes/thratta.js.',font=F(22,False),fill=ink); im.save(out)
