"""Grey layouts for the 'greylay' method. A tone that is wrong in the rough comes back as a wrong costume, so paint it out here first."""
from PIL import Image, ImageDraw, ImageFilter, ImageOps
im = Image.open("out/cast-krea2-edit/3.4-cast_krea2-edit_s1.png").convert("L"); d = ImageDraw.Draw(im)
d.polygon([(255, 395), (360, 395), (412, 650), (170, 650), (185, 560)], fill=215)     # the coat is white below the belt
d.polygon([(312, 800), (402, 822), (402, 866), (300, 866)], fill=150)                 # no tail
d.ellipse((655, 755, 870, 825), fill=165)                                             # the front jar is closed
im = ImageOps.autocontrast(im.filter(ImageFilter.GaussianBlur(9))).point(lambda v: 40+int(v*.8))
im.convert("RGB").save("out/roughs/3.4g.png")
