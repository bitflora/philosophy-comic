"""Fourth try at the two quiet faces, straight from the author's own straightened picture, like "stung". Copies of copies turned orange and doe-eyed. Into out/faces5."""
import runpy, os
m = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces.py")); F, L = m["F"], m["L"]
JOBS = [
 F("listening", "up-left", L, "He is listening to somebody on the left who is cleverer than he is, and he has stopped performing. His eyes are awake and open, of normal size, and rest steadily on the speaker on the left. The near eyebrow is lifted, with one small crease of thought above the nose. The lips are a little apart. Calm, curious, absorbed. No smirk, no fear."),
 F("uneasy", "up-left", L, "He has just noticed something that he would rather not have seen, and swallows it. His eyes are lowered and look down at something small at the lower left. The eyebrows are drawn together, with two creases between them. The mouth is shut tight, one corner pulled in, the jaw set hard and the throat tense. A grown man keeping quiet. No smile, no pout, no tears."),
]
for j in JOBS: j["seeds"] = [1, 2, 3]
