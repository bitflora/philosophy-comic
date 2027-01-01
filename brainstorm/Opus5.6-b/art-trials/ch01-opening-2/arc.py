"""The matching jar lost the thin arc in the sky. Painted back here, in the place picture, so that every panel gets the same one. It stays clear of the jar."""
from PIL import Image, ImageDraw, ImageFilter
im = Image.open("out/kit/jar-b_flux3_s2.png").convert("RGB"); W, H = im.size; k = 4
m = Image.new("L", (W*k, H*k), 0); cx, cy, rx, ry = .285*W, .485*H, .235*W, .40*H
ImageDraw.Draw(m).arc([(cx-rx)*k, (cy-ry)*k, (cx+rx)*k, (cy+ry)*k], 184, 356, fill=215, width=5*k)
m = m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6)); im.paste((244, 240, 226), (0, 0), m); im.save("refs/jar.png")
