"""Copy the chosen tries into refs/, and small 400 px copies (D43) into refinement/images. Run after every round: it skips what isn't drawn yet."""
import os
from PIL import Image, ImageDraw
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CHOSEN = {"head-front": "heads/front_flux3_s1", "head-right34": "heads/right34_flux3_s1", "head-profile-left": "heads/profile-left_flux3_s1", "head-profile-right": "heads/profile-right_flux3_s3",
          "head-below": "heads/below_flux3_s1", "head-above": "heads/above_flux3_s1", "face-stung": "faces/stung_flux3_s2", "face-glad": "faces/glad_flux3_s2", "face-expectant": "faces/expectant_flux3_s1",
          "face-surprised": "faces2/surprised_flux3_s2", "face-shouting": "faces2/shouting_flux3_s2", "face-straining": "faces2/straining_flux3_s1", "face-listening": "faces5/listening_flux3_s2", "face-uneasy": "faces5/uneasy_flux3_s3"}
for n, f in CHOSEN.items():
    if not os.path.exists(f"out/{f}.png"): continue
    im = Image.open(f"out/{f}.png").convert("RGB"); W, H = im.size
    if n == "face-uneasy": ImageDraw.Draw(im).rectangle((int(.05*W), int(.88*H), int(.165*W), int(.985*H)), fill=im.getpixel((20, H//2)))   # a stray scrap by his sleeve
    im.save(f"refs/{n}.png"); im.resize((400, 400), Image.LANCZOS).save(f"../../refinement/images/P1-{n}.jpg", quality=86)
