"""Second try at the two violent faces, drawn from his angry expression: a calm head kept its sleepy eyelids over a shouting mouth. Into out/faces2."""
import runpy, os
m = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces.py")); F, L = m["F"], m["L"]
A = "../ch01-opening-2/refs/seeker-angry"
JOBS = [
 F("shouting", A, L, "He shouts at the top of his voice across a whole square at somebody on the left, and his whole face is in it: the eyebrows slammed down to the lids with deep creases between them, the eyes narrowed and blazing, the nose wrinkled, the nostrils wide, the cheeks pulled up, the mouth wide open with even human teeth, no fangs, the cords of the neck standing out. His curls and the purple cord fly back."),
 F("straining", A, L, "He is being crushed in a wrestling hold, and doesn't give in, and his whole face is in it: the eyes are squeezed to slits, the eyebrows pressed down and together with deep creases between them, the nose wrinkled, the cheeks bunched up under the eyes, the even teeth clenched and the lips drawn back from them, a vein at the temple, sweat on the skin, wet curls stuck to his forehead. The chin is pressed down toward the scarf. No flying scraps around him."),
]
for j in JOBS: j["refs"] = [A+".png"]; j["seeds"] = [1, 2, 3]
