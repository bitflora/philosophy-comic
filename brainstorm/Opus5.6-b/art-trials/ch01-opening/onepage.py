"""Can one picture hold a whole page? Same kit, one prompt, four panels."""
from build import STYLE, LIGHT, SEEKER, DIOG, PHEME, PLACE
R = lambda i: f" from <ref_image_{i}>"
JOBS = [dict(name="onepage", model="flux3", size=[1024, 1536], seeds=[1, 2], refs=["place-jar", "seeker", "diogenes", "pheme-stand"], prompt=STYLE +
 "One comic book page with exactly four panels, separated by thin straight cream gutters and framed in black: one wide panel at the top, two square panels side by side in the middle, one wide panel at the bottom. The same three characters in every panel. " + LIGHT +
 "The place in every panel is the one in <ref_image_0>: " + PLACE["jar"] + ". "
 "Top panel, wide: " + SEEKER.format(r=R(1)) + " walks to the right past the small clay jars, " + PHEME.format(r=R(3)) + " at his heel. "
 "Middle left panel: close view of " + DIOG.format(r=R(2)) + ", staring straight at us, holding up his dark unlit iron lantern. "
 "Middle right panel: close-up of the young man's face, one eyebrow raised. "
 "Bottom panel, wide: the old man holds the lantern up in front of the young man's face, both in profile, the dog sitting between them. "
 "Same faces, clothes and colours as in the reference pictures. No text, no lettering, no speech balloons.")]
