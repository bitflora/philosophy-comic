"""The empty jar again, to match his shell: kit.py drew it without the handle and the crack. A cut of the shell alone shows what goes in."""
from kit import *
from PIL import Image
im = Image.open("refs/crab0.png").convert("RGB"); im.crop((60, 150, 860, 850)).save("refs/shell-cut.png")
JOBS = [J("jar-b", "flux3", LIGHT + "The view in <ref_image_0>: the same rows of tiny lidded pots, the same copper grass, the same sky. But the huge jar on the right is taken away, and in its place, as big as a hut and resting on the earth, lies the empty terracotta wine jar of <ref_image_1>: a big round loop handle stands up on top of it behind the neck, its thick round rim is broken by one jagged black crack, and dark cracks run down its belly. Its wide round mouth faces left toward us and is completely black and empty. Nobody is in it. No crab, no legs, no claws, no man." + NOBODY, [1472, 880], [1, 2, 3], ["jar0", "shell-cut"])]
