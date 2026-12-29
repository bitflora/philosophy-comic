"""python page.py ARTDIR OUT.jpg [picks.json] : letter the scene as three pages side by side.
ARTDIR holds <panel>*.png; picks.json maps panel -> file name when there are several. Balloons are drawn with Opus5.6's lettering code."""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "Opus5.6", "comic", "chapters", "ch01", "pages"))
from PIL import Image, ImageDraw
import page as L
sys.path.insert(0, HERE)
from panels import WORDS
W, H, M, G = 2064, 3132, 84, 24
w1 = W-2*M; w2 = (w1-G)//2
# page -> rows of (panels, height share)
LAY = {1: [(["1.1"], 35), (["1.2"], 25), (["1.3"], 40)], 2: [(["2.1"], 33), (["2.2", "2.3"], 29), (["2.4"], 38)], 3: [(["3.1"], 24), (["3.2", "3.3"], 34), (["3.4"], 42)]}
FOCUS = {"1.1": (.5, .15), "1.2": (.5, .4), "1.3": (.5, .1), "2.1": (.5, .38), "2.4": (.5, .0), "3.1": (.5, .4), "3.4": (.5, .3)}
PLACE = json.load(open(os.path.join(HERE, "balloons.json"))) if os.path.exists(os.path.join(HERE, "balloons.json")) else {}

def main(art, out, picks=None):
    picks = json.load(open(picks)) if picks else {}
    sheet = Image.new("RGB", (W*3+80, H), (90, 90, 90))
    for p, rows in LAY.items():
        im = Image.new("RGB", (W, H), L.PAPER); d = ImageDraw.Draw(im); y = M; room = H-2*M-G*(len(rows)-1); boxes = {}
        for keys, share in rows:
            h = room*share//100; x = M
            for k in keys:
                w = w1 if len(keys) == 1 else w2; f = picks.get(k) or next(iter(sorted(glob.glob(os.path.join(art, k+"*.png")))), None)
                if f:
                    f = f if os.path.exists(f) else os.path.join(art, f)
                    im.paste(L.fit(Image.open(f).convert("RGB"), w, h, *picks.get(k+" focus", FOCUS.get(k, (.5, .5)))), (x, y))
                d.rectangle((x-3, y-3, x+w+2, y+h+2), outline=L.INK, width=6); boxes[k] = (x, y, w, h); x += w+G
            y += h+G
        for k, (x, y, w, h) in boxes.items():
            for (who, text), q in zip(WORDS.get(k, []), picks.get(k+" balloons", PLACE.get(k, []))):
                L.balloon(im, x+q[0]*w, y+q[1]*h, (x+q[2]*w, y+q[3]*h) if q[2] is not None else None, text, None, (x-20, y-20, x+w+20, y+h+20))
        sheet.paste(im, ((p-1)*(W+40), 0))
    sheet.resize((sheet.width//2, sheet.height//2), Image.LANCZOS).save(out, quality=88)
if __name__ == "__main__": main(*sys.argv[1:])
