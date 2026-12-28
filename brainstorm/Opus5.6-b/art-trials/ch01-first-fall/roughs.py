"""Grey layouts for the 'greylay' method: only the camera and the bodies survive, no costume can be copied from them."""
from PIL import Image, ImageFilter, ImageOps
for k, f, box in (("1.3", "out/stage/1.3_krea2_s2.png", None), ("2.1", "out/stage/2.1_krea2_s1.png", None),
                  ("3.2", "out/stage/3.2_krea2_s4.png", None), ("4.2", "out/stage/4.2_krea2_s2.png", (130, 180, 1090, 984))):
    im = Image.open(f).convert("L"); im = im.crop(box).resize(im.size, Image.LANCZOS) if box else im
    im = ImageOps.autocontrast(im.filter(ImageFilter.GaussianBlur(6))).point(lambda v: 50+int(v*.7))
    im.convert("RGB").save(f"out/roughs/{k}g.png")
# A tone or shape that is wrong in the rough comes back as a wrong costume. So: a light mask in 3.2, and only a vague column where the boot is in 4.2.
from PIL import ImageDraw
im = Image.open("out/roughs/3.2g.png").convert("L"); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse((700, 285, 820, 415), fill=170)
Image.composite(Image.new("L", im.size, 225), im, m.filter(ImageFilter.GaussianBlur(9))).convert("RGB").save("out/roughs/3.2-fixg.png")
im = Image.open("out/roughs/4.2g.png").convert("L"); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle((520, 0, 1280, 1072), fill=255)
Image.composite(im.filter(ImageFilter.GaussianBlur(28)), im, m.filter(ImageFilter.GaussianBlur(20))).convert("RGB").save("out/roughs/4.2-fixg.png")
