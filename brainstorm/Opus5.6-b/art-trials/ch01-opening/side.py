"""Getting a true profile: the reference's own pose is copied, so give references that don't show the front pose."""
from kit import STYLE, PLAIN, J
C = "purple scarf, long white pleated coat with gold trim and gold embroidered hem, ragged patchwork cape of leopard hide, red cloth, blue scaled cloth and black cloth hanging from his shoulder down his back, brown satchel at his hip, brown boots"
T = "Full body picture in strict side profile, facing right: we see only the right side of his face, one eye, his nose pointing to the right edge of the picture. {} trudges to the right in mid-stride, one boot forward, the other heel lifted, head a little bowed, planting a plain knotty wooden staff ahead of him with his right hand. Nothing hangs from the staff. Black curly hair tied with a purple cord, gold earring, " + C + ". Alone, seen once."
JOBS = [
 J("side-fromback", "flux3", STYLE + T.format("The young man whose clothes and staff are in <ref_image_0> and whose face and hair are in <ref_image_1>") + PLAIN, [896, 1152], [1, 2], ["seeker-back", "seeker-face"]),
 J("side-k4b", "klein4b", "Redraw the young man from image 1 in a new pose. " + T.format("He") + " Same ink line, colours and clothes as image 1." + PLAIN, [896, 1152], [1, 2, 3], ["seeker"]),
 dict(J("side-krea", "krea2-edit", "The same young man in the same clothes, in a new pose. " + T.format("He") + PLAIN, [896, 1152], [1, 2], ["seeker", "seeker-back"]), place="beside (right of target)", boost=1.0),
]
