"""The cave exit page: his outline from the final back view (D45), filled black, so that no costume colour can leak into the silhouette panels."""
from PIL import Image, ImageDraw, ImageFilter
im = Image.open("refs/seeker-back2.png").convert("L")
m = im.point(lambda v: 255 if v < 215 else 0).filter(ImageFilter.MaxFilter(5))
pad = Image.new("L", (m.width+80, m.height+80), 0); pad.paste(m, (40, 40))
bg = pad.copy(); ImageDraw.floodfill(bg, (0, 0), 128)          # what the paper reaches is outside him
sil = bg.point(lambda v: 255 if v == 128 else 12).filter(ImageFilter.MaxFilter(5))
sil.convert("RGB").save("refs/sil-back.png")
w, h = sil.size
sil.crop((0, 0, w, int(h*.47))).convert("RGB").save("refs/sil-bust.png")
# the grim face with the hand up, from the fixed panel 1.2: refs/shade.png smirks, and the smirk is copied
Image.open("out/final/1.2-final_flux3_s2.png").convert("RGB").save("refs/shade-grim.png")
