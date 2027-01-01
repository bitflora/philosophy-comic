"""python sheet.py OUT.jpg WIDTH COLS PICTURES... : lay pictures side by side for looking at."""
import os, sys
from PIL import Image, ImageDraw
out, w, cols, fs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
ims = []
for f in fs: im = Image.open(f).convert("RGB"); ims.append(im.resize((w, round(im.height*w/im.width)), Image.LANCZOS))
rows = [ims[i:i+cols] for i in range(0, len(ims), cols)]; s = Image.new("RGB", (w*cols, sum(max(i.height for i in r) for r in rows))); d = ImageDraw.Draw(s); y = k = 0
for r in rows:
    for x, im in enumerate(r): s.paste(im, (x*w, y)); d.rectangle((x*w, y, x*w+150, y+14), fill="white"); d.text((x*w+3, y+1), os.path.basename(fs[k])[:26], fill="red"); k += 1
    y += max(i.height for i in r)
s.save(out, quality=88)
