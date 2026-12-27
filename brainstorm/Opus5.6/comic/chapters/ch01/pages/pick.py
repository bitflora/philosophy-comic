"""Copies the chosen drawings from art-trials into art/ (and pastes the corrected heads)."""
import glob, json, math, os
from PIL import Image, ImageDraw, ImageFilter
from plan import HERE, ROOT, KEEP, LAYOUT, boxes
T = os.path.join(ROOT, "art-trials"); OUT = os.path.join(HERE, "art"); os.makedirs(OUT, exist_ok=True)
PICK = json.load(open(os.path.join(HERE, "picks.json")))   # panel -> which try
HEAD = {"15.3": 1, "15.4": 2}
CROP = {"07.3": (0, .14, .86, 1), "20.1": (.085, 0, 1, 1)}                            # cut off a stray figure
B = json.load(open(os.path.join(T, "ch01h", "boxes.json")))
def bite(im):
    """the ring of toothmarks the model wouldn't draw"""
    w, h = im.size; cx, cy, rx, ry = .2*w, .69*h, .058*w, .05*h; d = ImageDraw.Draw(im)
    for i in range(14):
        a = math.tau*(i+.5)/14
        if abs(math.sin(a)) < .3: continue
        x, y = cx+rx*math.cos(a), cy+ry*math.sin(a); t = a+math.pi/2; l = .011*w
        d.line((x-l*math.cos(t), y-l*math.sin(t), x+l*math.cos(t), y+l*math.sin(t)), fill=(150, 24, 22), width=max(5, w//130))
def robe(im):
    """14.1: his clothes came out in the teacher's blue; make them his own drab green"""
    w, h = im.size; box = (int(.14*w), int(.3*h), int(.30*w), h); c = im.crop(box); px = c.load()
    for y in range(c.height):
        for x in range(c.width):
            r, g, b = px[x, y]
            if b > r+12: v = (r+g+b)/3; px[x, y] = (int(min(255, v*1.02)), int(v*.98), int(v*.74))
    im.paste(c, box[:2]); return im
def shift(im, f):
    o = Image.new("RGB", im.size, (14, 13, 16)); o.paste(im, (-int(f*im.width), 0)); return o
if __name__ == "__main__":
    for p in LAYOUT:
        for n in boxes(p):
            k = f"{p:02d}.{n}"
            if k in KEEP: im = Image.open(os.path.join(ROOT, "comic/art/local-models/round9", KEEP[k]+".png")).convert("RGB")
            else: im = Image.open(os.path.join(T, "ch01", f"{k}_s{PICK.get(k, 1)}.png")).convert("RGB")
            if k in HEAD:
                (l, t, r, b) = B[k][1]; w = r-l
                h = Image.open(os.path.join(T, "ch01h", f"h{k}_s{HEAD[k]}.png")).convert("RGB").resize((w, w), Image.LANCZOS)
                m = Image.new("L", (w, w), 0); ImageDraw.Draw(m).rectangle((12, 12, w-13, w-13), fill=255); im.paste(h, (l, t), m.filter(ImageFilter.GaussianBlur(5)))
            if k in CROP: a, b, c, d = CROP[k]; im = im.crop((int(a*im.width), int(b*im.height), int(c*im.width), int(d*im.height)))
            if k == "07.2": bite(im)
            if k == "12.3": ImageDraw.Draw(im).polygon([(140, 722), (198, 710), (198, 720), (145, 738)], fill=im.getpixel((160, 706)))   # a made-up signature
            if k == "14.1": im = robe(im)
            if k == "24.6": im = shift(im, .17)
            im.save(os.path.join(OUT, k+".png"))
    Image.open(os.path.join(OUT, "20.4.png")).crop((0, 60, 960, 1020)).save(os.path.join(OUT, "24.hub.png"))
