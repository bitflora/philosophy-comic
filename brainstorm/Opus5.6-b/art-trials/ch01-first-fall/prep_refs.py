"""Cut the two pictures the author named into clean reference pictures, and take the lantern off the staff. No model is used here."""
import os
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, "..", "..", "..")
r1 = Image.open(os.path.join(B, "MuseSpark1.3/review/images/P1-R1.jpg")).convert("RGB")
r2 = Image.open(os.path.join(B, "MuseSpark1.3/review/images/P3-R2.jpg")).convert("RGB")
def save(im, n): im.save(os.path.join(HERE, "refs", n + ".png")); print(n, im.size)
def wipe(im, poly, paper):
    """the lantern hangs over bare paper, so it is painted out with paper from beside it"""
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(poly, fill=255); m = m.filter(ImageFilter.GaussianBlur(1.2))
    x0, y0 = min(p[0] for p in poly)-4, min(p[1] for p in poly)-4; x1, y1 = max(p[0] for p in poly)+4, max(p[1] for p in poly)+4
    layer = im.copy(); layer.paste(im.crop(paper).resize((x1-x0, y1-y0)), (x0, y0)); im.paste(layer, (0, 0), m)
wipe(r1, [(38, 85), (68, 85), (74, 92), (100, 92), (104, 110), (107, 150), (111, 180), (113, 240), (38, 240)], (10, 260, 90, 420))
wipe(r1, [(735, 60), (825, 60), (846, 66), (866, 66), (868, 84), (858, 110), (846, 140), (836, 165), (826, 185), (815, 212), (735, 212)], (650, 200, 740, 320))
save(r1.crop((60, 0, 640, 1050)), "seeker-rest0"); save(r1.crop((630, 0, 1400, 1050)), "seeker-fight0")
save(r1.crop((215, 15, 435, 235)).resize((1040, 1040), Image.LANCZOS), "seeker-face0")
save(r1.crop((875, 130, 1085, 340)).resize((1040, 1040), Image.LANCZOS), "seeker-grin0")
save(r2.crop((40, 150, 990, 1320)), "plato0")
save(r2.crop((340, 240, 540, 440)).resize((1040, 1040), Image.LANCZOS), "plato-face0")
save(r2.crop((270, 550, 550, 730)).resize((1120, 720), Image.LANCZOS), "belt0")
