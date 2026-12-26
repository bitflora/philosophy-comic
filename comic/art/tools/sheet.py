"""Build the wanderer's design sheet from the rendered views. python3 sheet.py <render dir> <out.png>"""
import sys,os
from PIL import Image,ImageDraw,ImageFont
D,out=sys.argv[1:3]; W,H=2700,2050; bg=(247,238,214); ink=(20,16,31)
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
F=lambda s,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
def put(n,x,y,w=None,h=None,box=False):
    a=Image.open(f'{D}/sheet_{n}.png').convert('RGB');m=Image.open(f'{D}/sheet_{n}.mask.png').convert('L')
    k=(w/a.width) if w else h/a.height; sz=(round(a.width*k),round(a.height*k));a=a.resize(sz,3);m=m.resize(sz,3)
    if box: d.rectangle([x,y,x+sz[0],y+sz[1]],fill=(214,226,220))
    im.paste(a,(x,y),m)
    if box: d.rectangle([x,y,x+sz[0],y+sz[1]],outline=ink,width=5)
    return sz
d.text((60,40),'THE WANDERER',font=F(64),fill=ink); d.text((62,118),'Design sheet v1. Proposal: everything here can still change.',font=F(28,False),fill=ink)
for i,(n,l) in enumerate([('front','Front'),('tq','Three-quarter'),('side','Side'),('back','Back')]):
    put(n,-10+i*480,165,h=1040); d.text((263+i*480,1212),l,font=F(26),fill=ink,anchor='mm')
lab=[('on','Goggles on (default outdoors)'),('up','Goggles up (private, honest)'),('talk','Talking'),('hard','Hard stare'),('hand','Burnt palm, clean wrist'),('socket','Empty iron socket')]
for i,(n,l) in enumerate(lab):
    x=60+i*435; put(n,x,1245,w=410,box=True); d.text((x+205,1682),l,font=F(22),fill=ink,anchor='mm')
x=1960;y=190
d.text((x,y),'NEVER CHANGES',font=F(30),fill=ink);y+=50
for t in ['Coarse grey blanket coat, cape cut,\n  brick-red stripe, burnt ragged hem','Mustard cowl: his one warm colour','Bone slit goggles with leather strap','Black swept hair, one white lock\n  over his left brow, full short beard','Tall pole, empty iron socket on top','Burn scar across BOTH palms','Wrists and ankles bare, unmarked','Wide stance, right shoulder low','Rolled indigo trousers, rope sandals']:
    d.text((x,y),'• '+t,font=F(25,False),fill=ink,spacing=6); y+=42+34*t.count('\n')
y+=22;d.text((x,y),'NEVER DRAW',font=F(30),fill=ink);y+=50
for t in ['Shackles, cuffs or wrist wraps','A lit flame or anything in the socket\n  (until the story puts it there)','A sword, armour, a hood over the hair']:
    d.text((x,y),'• '+t,font=F(25,False),fill=ink,spacing=6); y+=42+34*t.count('\n')
sw=[('Coat','#9EA3AD'),('Stripe','#BD3D33'),('Cowl','#EDB84D'),('Trousers','#333D6B'),('Skin','#B87854'),('Hair','#17141F'),('Bone','#F2E6C2'),('Pole','#8C5C3D'),('Iron','#6B7585'),('Ink','#140D24')]
for i,(n,c) in enumerate(sw):
    x=60+i*262; d.rectangle([x,1750,x+235,1860],fill=c,outline=ink,width=4); d.text((x+4,1868),n,font=F(24),fill=ink); d.text((x+4,1900),c,font=F(22,False),fill=ink)
d.text((60,1965),'Drawn in code from one posable 3D figure (tools/wanderer.glsl), so every angle is the same man. ',font=F(24,False),fill=ink)
im.save(out)
