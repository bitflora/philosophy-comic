from PIL import Image
import json,os
B=os.path.expanduser('~/mnt/philosophy-comic/');T=B+'art-trials/';os.makedirs(T+'round7c',exist_ok=True)
C={'gate':('round7b/p05-gate_s2',(800,70,1060,330),'al-face','seen from the side, looking down, humble'),
'lens':('round7b/p07-lens_s2',(620,60,860,300),'al-face','seen from the side, uneasy; there is only a moustache and his chin and cheeks are shaved, no beard'),
'crack':('round7/p5-the-crack_s2',(410,235,620,445),'al-face','seen from the side, worried'),
'wheel':('round7b/p20-the-wheel_s2',(890,40,1130,280),'al-face','seen from the side, grave'),
'crowd':('round7b/p25-stand-still_s2',(190,60,400,270),'al-grin','seen from the side, laughing with delight')}
J=[]
sheet=Image.new('RGB',(5*300,300))
for i,(k,(p,b,f,t)) in enumerate(C.items()):
    c=Image.open(T+p+'.png').convert('RGB').crop(b).resize((1024,1024),Image.LANCZOS);c.save(f'{T}round7c/crop-{k}.png');sheet.paste(c.resize((296,296)),(i*300,0))
    J.append(dict(name=k,model='klein4b',prompt=f"Image 1 is a detail of a comic panel. Keep it exactly as it is: same head position, same direction, same clothes, same background, same inked comic style and colours. Change only the man's face and hair to those of the man in image 2: long soft plain lined face, limp jaw-length dull-brown hair, drooping brown moustache, faint stubble, no beard. He is {t}. No text, no border.",size=[1024,1024],seeds=[1,2,3,4],refs=[f'../art-trials/round7c/crop-{k}.png',f'refs/{f}.png']))
sheet.save(T+'round7c/contact-crops.jpg')
json.dump(J,open(B+'local-models/round7c.json','w'),indent=1);json.dump(C,open(T+'round7c/boxes.json','w'))
