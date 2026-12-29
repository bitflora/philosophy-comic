"""The author's final Seeker (D45, decisions/reference/seeker) without the lantern, which he doesn't have yet. White paper, so it's simply painted out."""
import os
from PIL import Image, ImageDraw
R = "../../../../decisions/reference/seeker/"
def cut(name, out, polys, scale=1.4):
    im = Image.open(R+name+".jpg").convert("RGB"); d = ImageDraw.Draw(im)
    for p in polys: d.polygon(p, fill=(254, 254, 254))
    im.resize((round(im.width*scale), round(im.height*scale)), Image.LANCZOS).save(f"refs/{out}.png")
cut("turn-three-quarter", "seeker-q", [[(20, 92), (47, 92), (60, 84), (72, 96), (84, 130), (86, 235), (20, 235)]])
cut("turn-back", "seeker-back2", [[(395, 88), (408, 80), (420, 92), (470, 92), (470, 240), (392, 240), (392, 130)]])
cut("expression-angry", "seeker-angry", [], 1.9)
cut("expression-sincere", "seeker-sincere", [], 1.9)
