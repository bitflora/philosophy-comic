"""Straighten his head before any model sees it. Three of his four final expressions lean the same way, and FLUX 3 copies the lean. No model is used."""
import os
from PIL import Image, ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__)))
O = "../ch01-opening-2/refs/"
def turn(src, deg, box=None):
    im = Image.open(src).convert("RGB")
    if box: im = im.crop([int(v*s) for v, s in zip(box, im.size*2)])
    return im.rotate(deg, Image.BICUBIC, expand=True, fillcolor=im.getpixel((3, 3)))
def keep(im, n, box=(0, 0, 1, 1)):
    im = im.crop([int(v*s) for v, s in zip(box, im.size*2)]); im.save(f"refs/{n}.png"); return im
a = keep(turn(O+"seeker-sincere.png", -22), "up-left", (.1, .05, .85, .8))     # turned to the left of the picture
keep(ImageOps.mirror(a), "up-right")                                         # and to the right. The fur is then on the wrong shoulder: the prompt says so
F = "../../../../decisions/reference/seeker/"
f = turn(F+"turn-front.jpg", -12, (.28, .01, .8, .24)); keep(f.resize((f.width*3, f.height*3), Image.LANCZOS), "up-front")
s = turn(F+"turn-side.jpg", 0, (.3, .01, 1, .24)); keep(s.resize((s.width*3, s.height*3), Image.LANCZOS), "side-left")
# The mirrored head: cover the fur, which is on his left shoulder and never on his right
from PIL import ImageDraw
im = Image.open("refs/up-right.png"); W, H = im.size
ImageDraw.Draw(im).polygon([(0, .69*H), (.20*W, .715*H), (.36*W, .80*H), (.40*W, H), (0, H)], fill="white"); im.save("refs/up-right.png")
