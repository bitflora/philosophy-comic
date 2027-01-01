"""Pheme's final pictures (D51, decisions/reference/pheme), copied into refs/ with the stray marks at the edges painted out.
Side, sitting and running are turned to face right, the way the two of them travel in these pages. No model is used here."""
import os
from PIL import Image, ImageDraw, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, "..", "..", "..", "..", "decisions", "reference", "pheme")
def cut(name, out, boxes=(), turn=False):
    im = Image.open(os.path.join(R, name+".jpg")).convert("RGB"); d = ImageDraw.Draw(im)
    for b in boxes: d.rectangle(b, fill=(254, 254, 254))
    if turn: im = ImageOps.mirror(im)
    im.save(os.path.join(HERE, "refs", out+".png")); print(out, im.size)
cut("turn-side", "pheme-side", [(0, 600, 60, 870)], True)
cut("turn-back", "pheme-back")
cut("turn-three-quarter", "pheme-quarter")
cut("pose-sitting", "pheme-sit", [(528, 580, 560, 620)], True)
cut("pose-running", "pheme-run", [(995, 590, 1060, 620)], True)
