"""The grey layout for 2.3, from Krea's staging. The black hole under the jar would come back as a hole, so it's painted over first."""
from PIL import Image, ImageDraw, ImageFilter, ImageOps
im = Image.open("out/stage/s2.3_krea2_s2.png").convert("L"); W, H = im.size
m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse((.43*W, .56*H, .71*W, .83*H), fill=255)
im = Image.composite(Image.new("L", im.size, 105), im, m.filter(ImageFilter.GaussianBlur(10)))
im = im.crop((int(.04*W), 0, W, int(.96*H))).resize((W, H), Image.LANCZOS)
ImageOps.autocontrast(im.filter(ImageFilter.GaussianBlur(6))).point(lambda v: 50+int(v*.7)).convert("RGB").save("refs/rough-2.3.png")
# The first try (out/r2, seeds 11 and 12) brought back two faults of the sketch: pots as big as barrels, and a jar without its loop handle. So both are mended in the grey.
im = Image.open("refs/rough-2.3.png").convert("L"); W, H = im.size
m = Image.new("L", im.size, 0); d = ImageDraw.Draw(m); d.polygon([(.72*W, .70*H), (.86*W, .62*H), (W, .58*H), (W, H), (.70*W, H)], fill=255); d.rectangle((0, .76*H, .065*W, H), fill=255)
im = Image.composite(Image.new("L", im.size, 128), im, m.filter(ImageFilter.GaussianBlur(14)))
h = Image.new("L", im.size, 0); ImageDraw.Draw(h).arc((.40*W, .045*H, .485*W, .26*H), 165, 375, fill=255, width=26)
im = Image.composite(Image.new("L", im.size, 105), im, h.filter(ImageFilter.GaussianBlur(3))); im.convert("RGB").save("refs/rough-2.3b.png")
