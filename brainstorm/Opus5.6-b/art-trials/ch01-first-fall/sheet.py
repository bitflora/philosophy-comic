"""python sheet.py OUT.jpg COLUMNS HEIGHT pic pic ... : contact sheet with file names"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
out, cols, H, fs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
ims = [Image.open(f).convert("RGB") for f in fs]; ims = [i.resize((round(i.width*H/i.height), H)) for i in ims]
rows = [list(zip(ims, fs))[i:i+cols] for i in range(0, len(ims), cols)]
W = max(sum(i.width+6 for i, _ in r) for r in rows); s = Image.new("RGB", (W, len(rows)*(H+24)), "white"); d = ImageDraw.Draw(s)
f = ImageFont.truetype("arial.ttf", 16)
for y, r in enumerate(rows):
    x = 0
    for i, n in r:
        s.paste(i, (x, y*(H+24)+22)); d.text((x+4, y*(H+24)+2), os.path.basename(n)[:-4], "black", font=f); x += i.width+6
s.save(out, quality=88)
