"""python page.py PICKS.json OUT.jpg : letter the scene as four pages side by side. PICKS maps panel -> picture, and "panel balloons" -> places
[[x, y, tail x, tail y, letters per line], ...] as fractions of the panel. Balloons and effects are drawn with Opus5.6's lettering code."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "Opus5.6", "comic", "chapters", "ch01", "pages"))
from PIL import Image, ImageDraw
import page as L
sys.path.insert(0, HERE)
from panels import WORDS
W, H, M, G = 2064, 3132, 84, 24
w1 = W-2*M; w2 = (w1-G)//2
LAY = [[(["1.1"], 29), (["1.2"], 18), (["1.3"], 53)], [(["2.1"], 34), (["2.2", "2.3"], 33), (["2.4"], 33)], [(["3.1"], 40), (["3.2"], 60)], [(["4.1"], 45), (["4.2"], 55)]]
def main(picks, out):
    P = json.load(open(picks, encoding="utf-8")); D = json.load(open(os.path.join(HERE, "balloons.json"), encoding="utf-8")); get = lambda k: P.get(k, D.get(k))
    sheet = Image.new("RGB", (W*4+120, H), (90, 90, 90))
    for p, rows in enumerate(LAY):
        im = Image.new("RGB", (W, H), L.PAPER); d = ImageDraw.Draw(im); y = M; room = H-2*M-G*(len(rows)-1); boxes = {}
        for keys, share in rows:
            h = room*share//100; x = M
            for k in keys:
                w = w1 if len(keys) == 1 else w2
                if P.get(k): im.paste(L.fit(Image.open(os.path.join(HERE, P[k])).convert("RGB"), w, h, *(get(k+" focus") or (.5, .5))), (x, y))
                d.rectangle((x-3, y-3, x+w+2, y+h+2), outline=L.INK, width=6); boxes[k] = (x, y, w, h); x += w+G
            y += h+G
        for k, (x, y, w, h) in boxes.items():
            for q in get(k+" sfx") or []: L.sfx(im, x+q[0]*w, y+q[1]*h, q[2], q[3], q[4])
            for (who, text), q in zip(WORDS.get(k, []), get(k+" balloons") or []):
                L.balloon(im, x+q[0]*w, y+q[1]*h, (x+q[2]*w, y+q[3]*h) if q[2] is not None else None, text, q[4] if len(q) > 4 else None, (x-20, y-20, x+w+20, y+h+20))
        sheet.paste(im, (p*(W+40), 0))
    sheet.resize((sheet.width*2//5, sheet.height*2//5), Image.LANCZOS).save(out, quality=88)
if __name__ == "__main__": main(*sys.argv[1:])
