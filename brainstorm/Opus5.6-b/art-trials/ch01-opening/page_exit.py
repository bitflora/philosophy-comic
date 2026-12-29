"""python page_exit.py picks-exit.json : lay out the cave exit page (page 0), same sheet, margins and frame as page.py. No words on it.
Writes out/page-exit.jpg (full size) and the small one for refinement/images (under 500 px, D43)."""
import json, sys
sys.argv, picks = sys.argv[:1], json.load(open(sys.argv[1]))
from PIL import Image, ImageDraw
sys.dont_write_bytecode = True; sys.path.insert(0, "../../../Opus5.6/comic/chapters/ch01/pages")
import page as L  # Opus5.6's, not the page.py here
W, H, M, G = 2064, 3132, 84, 24; w1 = W-2*M; w2 = (w1-G)//2  # the same as page.py here
ROWS = [(["0.1"], 24), (["0.2", "0.3"], 33), (["0.4"], 43)]
im = Image.new("RGB", (W, H), L.PAPER); d = ImageDraw.Draw(im); y = M; room = H-2*M-G*(len(ROWS)-1)
for keys, share in ROWS:
    h = room*share//100; x = M
    for k in keys:
        w = w1 if len(keys) == 1 else w2; a = Image.open(picks[k]).convert("RGB")
        lo, hi, g = picks.get(k+" levels", (0, 255, 1))          # black point, white point, gamma: crushes the outline to solid ink
        a = a.point([round(255*min(1, max(0, (v-lo)/(hi-lo)))**g) for v in range(256)]*3)
        if k+" tint" in picks: a = Image.merge("RGB", [c.point(lambda v, t=t: min(255, round(v*t+max(0, v-200)*(1-t)*4.6))) for c, t in zip(a.split(), picks[k+" tint"])])  # leaves white white
        if k+" crop" in picks: a = a.crop([round(f*s) for f, s in zip(picks[k+" crop"], a.size*2)])
        im.paste(L.fit(a, w, h, *picks.get(k+" focus", (.5, .5))), (x, y))
        d.rectangle((x-3, y-3, x+w+2, y+h+2), outline=L.INK, width=6); x += w+G
    y += h+G
im.save("out/page-exit.jpg", quality=92)
im.thumbnail((496, 496), Image.LANCZOS); im.save("../../refinement/images/P6-F1-waste-final-p0.jpg", quality=92)
