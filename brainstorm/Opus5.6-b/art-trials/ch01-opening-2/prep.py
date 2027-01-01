"""Collect the pictures that the kit is drawn from: the Seeker without his lantern, the old man and the old places from ch01-opening, Pheme from decisions/reference. No model is used."""
import os, shutil
from PIL import Image, ImageOps
OLD = "../ch01-opening/refs/"; P = "../../../../decisions/reference/pheme/"
for n in "walk seeker seeker-back2 seeker-q seeker-sincere seeker-angry shade-grim lantern pheme-side pheme-back pheme-sit".split(): shutil.copy(OLD+n+".png", "refs/"+n+".png")
for n in ("cave", "city", "jar2"): shutil.copy(OLD+f"place-{n}.png", f"refs/old-{n}.png")
Image.open(P+"turn-front.jpg").convert("RGB").save("refs/pheme-front.png")
ImageOps.mirror(Image.open(P+"turn-three-quarter.jpg").convert("RGB")).save("refs/pheme-quarter.png")     # faces right
Image.open(P+"mood-alert.jpg").convert("RGB").save("refs/pheme-alert.png")
# Opus5.6-f-P10-R1, the crab he upvoted, at full size: picture 4 of that job, in ComfyUI's output folder on the author's PC
shutil.copy(os.path.expanduser("~/tools/ComfyUI/output/P10-R1_s4_00001_.png"), "refs/crab0.png")
# Which try of each kit picture was chosen. Run this again after every kit round: it copies what has been drawn so far. refs/jar.png comes from arc.py.
CHOSEN = {"boot-up": "kit/boot-up_flux3_s1", "back-hand": "kit/back-hand_flux3_s1", "stroll": "kit/stroll_flux3_s2", "recoil": "kit/recoil_flux3_s2", "arms-wide": "kit/arms-wide_flux3_s3", "shoulder": "kit/shoulder_flux3_s3",
          "cave": "kit/cave_flux3_s2", "city": "kit/city_flux3_s2", "jar0": "kit/jar_flux3_s3", "pots": "kit/pots_flux3_s1", "old-face": "kit/old-face_flux3_s1", "crab-rise": "kit/crab-rise_flux3_s2", "crab-side": "kit/crab-side_flux3_s2", "crab-bow": "stage/crab-bow-b_flux3_s2"}
for n, f in CHOSEN.items():
    if os.path.exists(f"out/{f}.png"): shutil.copy(f"out/{f}.png", f"refs/{n}.png")
