"""Second try at three faces. In faces.py listening came out blank or alarmed, surprised goggle-eyed, and uneasy pouting. Draw like faces.py, into out/faces2."""
import runpy, os
m = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces.py")); F, FR, RI, L = (m[k] for k in ("F", "FR", "RI", "L"))
JOBS = [
 F("listening", "head-right34", RI, "He is listening closely to somebody on the right who is cleverer than he is, and he likes it. His eyes are open and steady, of normal size, fixed on the speaker; the near eyebrow is raised a little, the far one is level; there is a small crease of thought between them. The lips are closed and relaxed. Calm, awake and curious. No smile, no fear."),
 F("surprised", "head-front", FR, "Something has just happened that he did not expect, and for a moment he has no face ready. His eyes are open a little wider than normal, the irises fully visible and touching both lids, the eyebrows lifted, the lips parted by a finger's width. Restrained and realistic, not comical. No smile, no anger, no horror."),
 F("uneasy", "head-front", FR, "He has seen something that he would rather not have seen, and says nothing. His head faces us, but his eyes look down and away to the left of the picture. The eyebrows are drawn slightly together and down, with two small creases between them. The mouth is closed, straight and tight, the corners level, and the jaw is set hard. Restrained and realistic. No smile, no pout."),
]
