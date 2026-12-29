"""python compare.py OUT.jpg : the same six panels, one row per model, for choosing a look."""
import json, sys
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=True: ImageFont.truetype("arialbd.ttf" if b else "arial.ttf", s)
COLS = {"1.3": 540, "2.1": 760, "2.2": 430, "2.4": 760, "3.2": 480, "4.2": 510}; H = 430
P = lambda n: json.load(open(f"picks/{n}.json"))
ROWS = [("A. FLUX 3 Klein", "pictures of the cast, ring, holds and layouts", P("flux3")), ("B. FLUX.2 Klein 4B", "the same, minus the extra mask picture", P("klein4b")),
        ("C. Krea 2 Edit", "the same, but only two pictures at a time", P("krea2-edit")), ("Z-Image Turbo", "words only (it can't take pictures)", {k: f"out/r1/{k}-words_zimage_s1.png" for k in ("1.3", "2.1", "3.2")})]
im = Image.new("RGB", (sum(COLS.values())+10*len(COLS)+10, len(ROWS)*(H+62)+10), "white"); d = ImageDraw.Draw(im)
for r, (name, note, picks) in enumerate(ROWS):
    y = r*(H+62)+10; d.text((12, y+6), name, "black", F(32)); d.text((24+d.textlength(name, F(32)), y+14), note, (90, 90, 90), F(24, False)); x = 10
    for k, w in COLS.items():
        if k in picks:
            a = Image.open(picks[k]).convert("RGB"); s = max(w/a.width, H/a.height); a = a.resize((round(a.width*s), round(a.height*s)), Image.LANCZOS)
            im.paste(a.crop(((a.width-w)//2, (a.height-H)//2, (a.width-w)//2+w, (a.height-H)//2+H)), (x, y+50))
        x += w+10
im.save(sys.argv[1], quality=86)
