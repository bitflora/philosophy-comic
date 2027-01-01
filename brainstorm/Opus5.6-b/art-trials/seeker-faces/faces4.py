"""Third try at the two quiet faces, started from faces with open eyes: his calm head kept its heavy lids whatever the words said. Into out/faces4."""
import runpy, os
m = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces.py")); F, FR, RI = m["F"], m["FR"], m["RI"]
JOBS = [
 F("listening", "start-listening", RI, "He is listening to somebody on the right who is cleverer than he is, and he is taken with it. His eyes are open and clear, a little less wide than in the reference, and look steadily to the right. The eyebrows are relaxed and level, the near one slightly raised, the forehead smooth. The lips are closed, with the beginning of a smile at one corner. Calm, awake, absorbed. No fear, no worry."),
 F("uneasy", "face-surprised", FR, "He has just noticed something that he would rather not have seen, and says nothing. His head faces us, but both eyes look sharply sideways to the left edge of the picture, the irises in the corners of the eyes, the lids half lowered. The eyebrows are drawn together, with two small creases between them. The mouth is shut tight in a straight line and the jaw is set hard. No open mouth, no smile, no pout."),
]
