"""The same panels, one row per model, for choosing a look. Uses the picks-*.json files."""
import json
from PIL import Image, ImageDraw, ImageFont
F = lambda s, b=True: ImageFont.truetype("arialbd.ttf" if b else "arial.ttf", s)
COLS, H = ["1.1", "2.3", "2.4", "3.1", "3.2"], 430
SIZE = {"1.1": 645, "2.3": 430, "2.4": 645, "3.1": 645, "3.2": 430}
ROWS = [("A. FLUX 3 Klein", "with references, 13 to 76 s a picture", json.load(open("picks-flux3.json"))),
        ("B. FLUX.2 Klein 4B", "with references, 2 to 13 s", json.load(open("picks-klein4b.json"))),
        ("C. Krea 2 Edit", "with references, 16 to 43 s", json.load(open("picks-krea2-edit.json"))),
        ("Z-Image Turbo", "words only (it can't take references), 8 to 14 s", {k: f"out/words/{k}-words_zimage_s1.png" for k in ("1.1", "2.4")})]
im = Image.new("RGB", (sum(SIZE.values())+10*len(COLS)+10, len(ROWS)*(H+62)+10), "white"); d = ImageDraw.Draw(im)
for r, (name, note, picks) in enumerate(ROWS):
    y = r*(H+62)+10; d.text((12, y+6), name, "black", F(32)); d.text((24+d.textlength(name, F(32)), y+14), note, (90, 90, 90), F(24, False)); x = 10
    for k in COLS:
        w = SIZE[k]
        if k in picks:
            a = Image.open(picks[k]).convert("RGB"); s = max(w/a.width, H/a.height); a = a.resize((round(a.width*s), round(a.height*s)), Image.LANCZOS)
            im.paste(a.crop(((a.width-w)//2, (a.height-H)//2, (a.width-w)//2+w, (a.height-H)//2+H)), (x, y+50))
        x += w+10
im.save("out/compare.jpg", quality=88)
