"""Lay out and letter chapter 1.
python page.py [--proof] [page numbers]   -> out/page-NN.jpg (spreads are double width)
python page.py --book                     -> out/ch01.pdf and out/ch01.cbz
Panels come from art/NN.N.png (or .jpg). Words come from ../script.md. Balloon places come from balloons.json:
  "05.1": {"focus": [0.5, 0.4], "b": [[x, y, tailx, taily, width], ...]}
x, y is the balloon's centre, tail its speaker's mouth, all as fractions of the panel; width in letters per line (optional). No tail: null.
--proof draws a grid of tenths and leaves the balloons out where no place is given."""
import json, math, os, re, sys, zipfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from plan import LAYOUT, SPREADS, boxes, W, H, M, HERE
PAPER, INK = (253, 250, 241), (14, 13, 16)
F = lambda n, s: ImageFont.truetype(os.path.join(HERE, "fonts", n), s)
SIZE = 40
REG, BI, SFXF = F("ComicNeue-Bold.ttf", SIZE), F("ComicNeue-BoldItalic.ttf", SIZE), "Bangers-Regular.ttf"
SS = 2

def script():
    """panel -> [(speaker, words)]"""
    out, key = {}, None
    for line in open(os.path.join(HERE, "..", "script.md"), encoding="utf-8"):
        line = line.strip()
        if line.startswith("## "): key = None
        m = re.match(r"\*\*01\.(\d\d)\.(\d+)\*\*", line)
        if m: key = f"{m[1]}.{m[2]}"; out[key] = []; continue
        m = re.match(r"([A-Z][A-Z ]+?)(?: \((\w+)\))?: (.+)", line)
        if key and m and not m[3].startswith("(none"):
            out[key].append((m[1], re.sub(r"\s*\[QUOTE.*?\]", "", m[3])))
    return out
WORDS = script()
BAL = json.load(open(os.path.join(HERE, "balloons.json"), encoding="utf-8")) if os.path.exists(os.path.join(HERE, "balloons.json")) else {}

def tokens(text):
    out, em = [], False
    for part in re.split(r"(\*)", text):
        if part == "*": em = not em; continue
        for i, w in enumerate(re.split(r"(\s+)", part)):
            if w: out.append((w, em))
    words, cur = [], []          # a word may mix plain and stressed pieces
    for w, e in out:
        if w.isspace():
            if cur: words.append(cur); cur = []
        else: cur.append((w, e))
    if cur: words.append(cur)
    return words

def wlen(word): return sum((BI if e else REG).getlength(t) for t, e in word)

def wrap(text, maxw):
    sp, lines, cur, cw = REG.getlength(" "), [], [], 0
    for w in tokens(text):
        l = wlen(w)
        if cur and cw+sp+l > maxw: lines.append((cur, cw)); cur, cw = [], 0
        cw += (sp if cur else 0)+l; cur.append(w)
    lines.append((cur, cw)); return lines

def best(text, width=None):
    """break the words into an even block about twice as wide as high"""
    total = sum(wlen(w)+REG.getlength(" ") for w in tokens(text))
    if width: return wrap(text, width*REG.getlength("n"))
    lh, pick = SIZE*1.08, None
    for n in range(1, 9):
        for f in (1.0, 1.08, 1.16, 1.25):
            ls = wrap(text, max(total/n*f, max(wlen(w) for w in tokens(text))))
            w = max(l[1] for l in ls); h = len(ls)*lh
            rag = sum((w-l[1])**2 for l in ls)**.5/w
            s = abs(math.log((w/h)/2.1))+rag*.5+(.6 if len(ls) > 1 and ls[-1][1] < w*.35 else 0)
            if pick is None or s < pick[0]: pick = (s, ls)
    return pick[1]

def balloon(im, cx, cy, tail, text, width=None, clip=None):
    lines = best(text, width); lh = SIZE*1.08
    w = max(l[1] for l in lines); h = len(lines)*lh
    rx, ry = w/2+34+w*.055, h/2+24+h*.09
    x0, y0, x1, y1 = clip
    cx = min(max(cx, x0+rx+8), x1-rx-8) if 2*rx+16 < x1-x0 else (x0+x1)/2
    cy = min(max(cy, y0+ry+8), y1-ry-8)
    pad = 14; far = [cx-rx, cy-ry, cx+rx, cy+ry]
    if tail: far = [min(far[0], tail[0]), min(far[1], tail[1]), max(far[2], tail[0]), max(far[3], tail[1])]
    ox, oy = int(far[0]-pad), int(far[1]-pad); bw, bh = int(far[2]+pad-ox)+1, int(far[3]+pad-oy)+1
    m = Image.new("L", (bw*SS, bh*SS), 0); d = ImageDraw.Draw(m)
    n = 2.6                       # squarish oval: holds words better than an ellipse
    pts = [(cx+rx*math.copysign(abs(math.cos(a))**(2/n), math.cos(a)), cy+ry*math.copysign(abs(math.sin(a))**(2/n), math.sin(a))) for a in [i*math.tau/160 for i in range(160)]]
    T = lambda ps: [((x-ox)*SS, (y-oy)*SS) for x, y in ps]
    d.polygon(T(pts), fill=255)
    if tail:
        dx, dy = tail[0]-cx, tail[1]-cy; L = math.hypot(dx, dy) or 1; ux, uy = dx/L, dy/L
        edge = 1/((abs(ux)/rx)**n+(abs(uy)/ry)**n)**(1/n); run = L-edge
        if run > 14:
            run = min(run, 230); b = 17; e = edge-26; tip = edge+run
            q = (-uy, ux); bend = min(run, 120)*.14
            c1 = [(cx+ux*(e+(tip-e)*t)+q[0]*(b*(1-t)+bend*math.sin(t*math.pi)), cy+uy*(e+(tip-e)*t)+q[1]*(b*(1-t)+bend*math.sin(t*math.pi))) for t in [i/16 for i in range(17)]]
            c2 = [(cx+ux*(e+(tip-e)*t)-q[0]*(b*(1-t)-bend*math.sin(t*math.pi)), cy+uy*(e+(tip-e)*t)-q[1]*(b*(1-t)-bend*math.sin(t*math.pi))) for t in [i/16 for i in range(17)]]
            d.polygon(T(c1+c2[::-1]), fill=255)
    small = m.resize((bw, bh), Image.LANCZOS)
    ink = m.filter(ImageFilter.MaxFilter(9)).resize((bw, bh), Image.LANCZOS)
    im.paste(INK, (ox, oy), ink); im.paste((255, 255, 253), (ox, oy), small)
    d = ImageDraw.Draw(im); y = cy-h/2+lh*.5; sp = REG.getlength(" ")
    for ws, lw in lines:
        x = cx-lw/2
        for word in ws:
            for t, e in word:
                f = BI if e else REG; d.text((x, y), t, font=f, fill=INK, anchor="lm"); x += f.getlength(t)
            x += sp
        y += lh
    return (cx-rx, cy-ry, cx+rx, cy+ry)

def sfx(im, cx, cy, text, size, angle=-8, fill=(236, 186, 60)):
    f = F(SFXF, size); w = int(f.getlength(text)); t = Image.new("RGBA", (w+80, int(size*1.5)+40), (0, 0, 0, 0))
    ImageDraw.Draw(t).text(((w+80)/2, (size*1.5+40)/2), text, font=f, fill=fill, stroke_width=max(4, size//16), stroke_fill=INK, anchor="mm")
    t = t.rotate(angle, Image.BICUBIC, expand=True); im.paste(t, (int(cx-t.width/2), int(cy-t.height/2)), t)

def art(k):
    for e in (".png", ".jpg"):
        p = os.path.join(HERE, "art", k+e)
        if os.path.exists(p): return Image.open(p).convert("RGB")
    return None

def fit(a, w, h, fx, fy):
    s = max(w/a.width, h/a.height); cw, ch = w/s, h/s
    cw, ch = min(cw, a.width), min(ch, a.height); x = max(0, (a.width-cw)*fx); y = max(0, (a.height-ch)*fy)
    a = a.resize((w, h), Image.LANCZOS, box=(x, y, min(x+cw, a.width), min(y+ch, a.height)))
    return a.filter(ImageFilter.UnsharpMask(2, 60, 2)) if s > 1.15 else a

def wedge(n):
    """page 24: the panel's outline as a slice of the wheel"""
    cx, cy, t = W/2, H/2, 26; x0, y0, x1, y1 = M, M, W-M, H-M; g = 12
    k = math.tan(math.radians(22)); hh = cy-y0; dx = hh*k
    P = {1: [(cx, cy), (cx-dx, y0), (cx+dx, y0)], 2: [(cx, cy), (cx+dx, y0), (x1, y0), (x1, cy)], 3: [(cx, cy), (x1, cy), (x1, y1), (cx+dx, y1)],
         4: [(cx, cy), (cx+dx, y1), (cx-dx, y1)], 5: [(cx, cy), (cx-dx, y1), (x0, y1), (x0, cy)], 6: [(cx, cy), (x0, cy), (x0, y0), (cx-dx, y0)]}
    return P[n]

def page(p, proof=False):
    spread = p in SPREADS; im = Image.new("RGB", (W*2 if spread else W, H), (14, 13, 16) if p in (27,) else PAPER)
    d = ImageDraw.Draw(im); B = boxes(p); log = []
    for n, (x, y, w, h) in B.items():
        k = f"{p:02d}.{n}"; a = art(k); s = BAL.get(k, {}); fx, fy = s.get("focus", [.5, .4])
        a = fit(a, w, h, fx, fy) if a else Image.new("RGB", (w, h), (200, 200, 200))
        if LAYOUT[p] == "wheel":
            m = Image.new("L", (W, H), 0); q = wedge(n); ImageDraw.Draw(m).polygon(q, fill=255)
            full = Image.new("RGB", (W, H)); full.paste(a, (x, y)); im.paste(full, (0, 0), m)
        else:
            im.paste(a, (x, y)); d.rectangle((x-3, y-3, x+w+2, y+h+2), outline=INK, width=6)
        if proof:
            for i in range(1, 10):
                d.line((x+w*i/10, y, x+w*i/10, y+h), fill=(255, 0, 200), width=2 if i != 5 else 5); d.line((x, y+h*i/10, x+w, y+h*i/10), fill=(255, 0, 200), width=2 if i != 5 else 5)
            d.text((x+12, y+8), k, font=F(SFXF, 64), fill=(255, 0, 200), stroke_width=4, stroke_fill="white")
    if LAYOUT[p] == "wheel":
        for n in B: q = wedge(n); d.line(q+[q[0], q[1]], fill=PAPER, width=26, joint="curve")
        for n in B: pass
        d.rectangle((0, 0, W, M-1), fill=PAPER); d.rectangle((0, H-M, W, H), fill=PAPER); d.rectangle((0, 0, M-1, H), fill=PAPER); d.rectangle((W-M, 0, W, H), fill=PAPER)
        hub = art("24.hub"); r = 330
        if hub:
            hub = hub.resize((2*r, 2*r), Image.LANCZOS); m = Image.new("L", (4*r, 4*r), 0); ImageDraw.Draw(m).ellipse((0, 0, 4*r-1, 4*r-1), fill=255)
            d.ellipse((W/2-r-16, H/2-r-16, W/2+r+16, H/2+r+16), fill=INK); im.paste(hub, (W//2-r, H//2-r), m.resize((2*r, 2*r), Image.LANCZOS))
    if p == 27 and art("27.crack") is None: pass
    for n, (x, y, w, h) in B.items():
        k = f"{p:02d}.{n}"; places = BAL.get(k, {}).get("b", []); lines = WORDS.get(k, [])
        if len(places) != len(lines):
            log.append(f"{k}: {len(lines)} lines, {len(places)} places")
        clip = (M-40, M-40, im.width-M+40, H-M+40) if LAYOUT[p] == "wheel" else (x-26, y-26, x+w+26, y+h+26)
        for (who, text), q in zip(lines, places):
            cx, cy = x+q[0]*w, y+q[1]*h; tail = (x+q[2]*w, y+q[3]*h) if len(q) > 3 and q[2] is not None else None
            if who == "SFX": sfx(im, cx, cy, text, q[4] if len(q) > 4 else 150)
            elif who == "CAPTION":
                f = F(SFXF, 120); tw = f.getlength(text); d.rectangle((cx-tw/2-36, cy-78, cx+tw/2+36, cy+78), fill=PAPER, outline=INK, width=6); d.text((cx, cy), text, font=f, fill=INK, anchor="mm")
            else: balloon(im, cx, cy, tail, text, q[4] if len(q) > 4 else None, clip)
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    im.save(os.path.join(HERE, "out", f"{'proof' if proof else 'page'}-{p:02d}.jpg"), quality=90, dpi=(300, 300)); return log

def book():
    files = [os.path.join(HERE, "out", f"page-{p:02d}.jpg") for p in LAYOUT]
    ims = [Image.open(f).convert("RGB") for f in files]
    ims[0].save(os.path.join(HERE, "out", "ch01.pdf"), save_all=True, append_images=ims[1:], resolution=300, quality=88)
    with zipfile.ZipFile(os.path.join(HERE, "out", "ch01.cbz"), "w") as z:
        for f in files: z.write(f, os.path.basename(f))

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--book" in a: book()
    else:
        for p in [int(x) for x in a if x.isdigit()] or list(LAYOUT):
            for l in page(p, "--proof" in a): print(l)
