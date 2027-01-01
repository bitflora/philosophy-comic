"""python page.py picks.json : lay out and letter the opening, pages 0 to 4. Page 0's three outline panels are the old ones from ch01-opening.
picks.json: panel -> picture; "<panel> focus" -> which part to keep; "<panel> balloons" -> [[x, y, tail x, tail y], ...] as fractions of the panel.
Writes out/page-N.jpg (full size) and the small ones for refinement/images (under 500 px, D43)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; picks = json.load(open(sys.argv[1])); sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "Opus5.6", "comic", "chapters", "ch01", "pages"))
from PIL import Image, ImageDraw
import page as L  # Opus5.6's
os.chdir(HERE)
W, H, M, G = 2064, 3132, 84, 24
LAY = {0: [(["0.1"], 24), (["0.2", "0.3"], 33), (["0.4"], 43)], 1: [(["1.1"], 37), (["1.2"], 19), (["1.3"], 44)], 2: [(["2.1"], 33), (["2.2"], 21), (["2.3"], 46)],
       3: [(["3.1"], 41), (["3.2", "3.3"], 25), (["3.4"], 34)], 4: [(["4.1"], 43), (["4.2"], 18), (["4.3"], 39)]}
WORDS = {"3.1": ["Why the lantern? The sun is up, old man.", "It hasn't helped."], "3.3": ["No."], "3.4": ["What are you looking for?", "A man."],
         "4.1": ["Then look again. Or maybe in that city over there?"], "4.2": ["No. There are no men there."]}
OLD = json.load(open("../ch01-opening/picks-exit.json"))
def old(k):
    """The outline panels of page 0, finished as page_exit.py in ch01-opening does it."""
    a = Image.open("../ch01-opening/"+OLD[k]).convert("RGB"); lo, hi, g = OLD[k+" levels"]
    a = a.point([round(255*min(1, max(0, (v-lo)/(hi-lo)))**g) for v in range(256)]*3)
    if k+" tint" in OLD: a = Image.merge("RGB", [c.point(lambda v, t=t: min(255, round(v*t+max(0, v-200)*(1-t)*4.6))) for c, t in zip(a.split(), OLD[k+" tint"])])
    return a.crop([round(f*s) for f, s in zip(OLD[k+" crop"], a.size*2)]) if k+" crop" in OLD else a
for p, rows in LAY.items():
    im = Image.new("RGB", (W, H), L.PAPER); d = ImageDraw.Draw(im); y = M; room = H-2*M-G*(len(rows)-1); boxes = {}
    for keys, share in rows:
        h = room*share//100; x = M; w = (W-2*M-G*(len(keys)-1))//len(keys)
        for k in keys:
            a = old(k) if k in ("0.1", "0.2", "0.3") else Image.open(picks[k]).convert("RGB") if k in picks else None
            if a: im.paste(L.fit(a, w, h, *picks.get(k+" focus", (.5, .5))), (x, y))
            d.rectangle((x-3, y-3, x+w+2, y+h+2), outline=L.INK, width=6); boxes[k] = (x, y, w, h); x += w+G
        y += h+G
    for k, (x, y, w, h) in boxes.items():
        for text, q in zip(WORDS.get(k, []), picks.get(k+" balloons", [])):
            L.balloon(im, x+q[0]*w, y+q[1]*h, (x+q[2]*w, y+q[3]*h) if q[2] is not None else None, text, None, (x-20, y-20, x+w+20, y+h+20))
    im.save(f"out/page-{p}.jpg", quality=92); im.thumbnail((496, 496), Image.LANCZOS); im.save(f"../../refinement/images/P6-F1-crab-p{p}.jpg", quality=92)
