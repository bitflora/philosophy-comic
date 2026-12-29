"""Climbing into the jar is a prop: FLUX 3 can't stage it from words, so cut it from the panel where the grey layout got it right."""
from PIL import Image
im = Image.open("out/greylay-flux3-r3/3.4-greylay_flux3_s3.png").convert("RGB"); w, h = im.size
im.crop((int(w*.50), int(h*.02), w, int(h*.86))).save("refs/climb.png")
