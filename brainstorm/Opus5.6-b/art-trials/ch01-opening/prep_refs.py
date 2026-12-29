"""Cut the two pictures the author named into clean reference pictures. No model is used here."""
import os
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, "..", "..", "..")
seeker = Image.open(os.path.join(B, "MuseSpark1.3/review/images/P1-R2.jpg")).convert("RGB")
skia = Image.open(os.path.join(B, "MuseSpark1.3/initial/images/P2-3.jpg")).convert("RGB")
def save(im, n): im.save(os.path.join(HERE, "refs", n + ".png")); print(n, im.size)
save(seeker.crop((55, 60, 150, 225)).resize((588, 1020), Image.LANCZOS), "lantern-crop")
# the lantern hangs over bare paper, so it can be painted out with paper from beside it
mask = Image.new("L", seeker.size, 0); d = ImageDraw.Draw(mask)
d.polygon([(60, 62), (95, 62), (98, 71), (106, 77), (110, 88), (114, 92), (120, 100), (127, 140), (131, 170), (134, 218), (60, 218)], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(1))
paper = seeker.crop((20, 230, 98, 390)); paper = paper.resize((80, 160))
clean = seeker.copy(); layer = seeker.copy(); layer.paste(paper, (58, 60)); clean.paste(layer, (0, 0), mask)
save(clean.crop((60, 0, 620, 925)), "seeker")
save(clean.crop((205, 0, 445, 240)).resize((1040, 1040), Image.LANCZOS), "seeker-face")
save(skia.crop((170, 320, 660, 900)), "pheme-cut")
save(skia.crop((360, 330, 660, 630)).resize((900, 900), Image.LANCZOS), "pheme-face")
clean.crop((55, 20, 245, 260)).resize((760, 960)).save(os.path.join(HERE, "out", "_zoom.png"))
