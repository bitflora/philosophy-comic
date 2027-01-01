"""Six views of his head at rest. Draw with: python ../ch01-opening-2/draw.py ../seeker-faces/heads.py ../seeker-faces/out/heads"""
from words import STYLE
LOOK = "black, thick, tightly curled hair with loose strands over the forehead, tied at the nape with a purple cord, heavy black eyebrows, heavy-lidded brown eyes, long face, straight nose, strong jaw, no beard, light olive-tan skin, a small gold hoop in each ear, a faded purple scarf round his neck, white coat with a high gold-trimmed collar and a black chest panel with gold buttons"
REST = "His face is at rest: eyes open and attentive, lips closed, no smile. "
PLAIN = " Head and shoulders only, hands not visible. Plain white background, no scenery, no text, no lettering, no signature, no border."
FUR_R = "leopard hide on his left shoulder only, which is on the right of the picture; his other shoulder is plain white coat"
R = "../seeker-faces/refs/"
def H(name, view, fur, ref, size=[1024, 1024]):
    return dict(name=name, model="flux3", seeds=[1, 2, 3], size=size, refs=[R+ref+".png"],
      prompt=STYLE + f"Portrait of the young man from <ref_image_0>, the same man with the same face, alone, seen once, from a new angle. {view} {REST}({LOOK}, {fur}.)" + PLAIN)
JOBS = [
 H("front", "Seen exactly from the front, his face turned straight to us and perfectly symmetrical: both ears visible, the nose in the middle. His head is upright and level, not tilted, the neck straight. He looks straight at us.", FUR_R, "up-front"),
 H("right34", "Three-quarter view, his face turned to the right of the picture. His head is upright and level, not tilted. He looks to the right, past us.", FUR_R, "up-right"),
 H("profile-left", "Strict side profile, facing left, only one eye visible. His head is upright and level, the chin neither raised nor lowered. He looks straight ahead to the left.", "leopard hide on his left shoulder, which is the near one", "side-left"),
 H("profile-right", "Strict side profile, facing right, only one eye visible. We see his right side. His head is upright and level. He looks straight ahead to the right.", "the near shoulder, his right one, is plain white coat with gold trim, without any fur", "up-right"),
 H("below", "Seen steeply from below, from the height of his belt, face turned a little to the left: we see the underside of his jaw and chin and his nostrils, and he looks away over our heads into the distance.", FUR_R, "up-left"),
 H("above", "Seen steeply from above, the camera over him: the top of his curly head is nearest to us, his face is foreshortened below it, turned up to us, and he looks up into our eyes from under his eyebrows.", FUR_R, "up-front"),
]
