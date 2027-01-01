"""The shot cards (GUIDE.md, section 2), and the prompts made from them.
python shots.py cards > SHOTS.md            the cards, for reading
python shots.py PANELS SEEDS > jobs/x.json  PANELS is a comma list, 'all', or a page such as 'p2'
{S} {P} {D} {L} stand for the Seeker, Pheme, Diogenes and the lantern: the first time in a prompt they become the full description with its picture, after that a short name."""
import json, sys
from words import *
CARDS = {
 "0.4": dict(shape="wide, big", size=[1536, 1024], place=None, look=FRONT, refs=dict(face="shade-grim", S="seeker", P="pheme-front"),
  beat="There he is, and he can't see a thing.", repeats="0.1 to 0.3 are all outlines from behind. This is the first colour and the first face.", clear="",
  camera="Low view from in front, from the knees up, large, in the middle of the picture. Directly behind, a huge pitch-black cave mouth in a dark red cliff.",
  body="{S}, whose face, hair and raised hand are those in <ref_image_0>, has just stepped out of the cave. He shades his eyes: his right hand is raised to his brow like the peak of a cap, palm down, fingers straight and together. His left arm is stretched out to the side and his left fist is closed tightly around the middle of his {staff}, planted upright on the right of the picture. On the left of the picture, a step behind him and half still in the black shadow of the cave, stands {P}, small beside him: the top of her head is no higher than his belt buckle, in the lower half of the picture. Seen from the front, so no tail is visible. Her ears hang, and she looks out past us.",
  face="Blinded after the long dark, he squints, eyes almost shut under a hard dark band of shadow, brows drawn together, mouth closed with the corners turned down, no smile at all.",
  props="There is only this one staff. The light is so strong that the ground and the rock at the edges of the picture bleach out to white paper."),
 "1.1": dict(shape="wide", size=[1472, 832], place="cave", look=SIDE, refs=dict(S="boot-up", P="pheme-side"),
  beat="A new world, and he takes it in like a man looking over a purchase.", repeats="0.4 was close and from the front. This is far off and from the side, with his boot up.", clear="",
  camera="Very wide view from the side. The figures are small against the high cliff, in the middle of the picture, with the whole open plain before them on the right.",
  body="{S}, in the pose of <ref_image_1>, has his right boot planted high on a boulder that sticks out of the grass, and leans forward over the raised knee, facing right. He holds his {staff} upright in front of the boulder. The wind blows his cape and the skirt of his coat out behind him to the left. Behind him, up to her chest in the copper grass, {P} stands facing right, nose lifted to the wind.",
  face="His chin is lifted and he looks far out to the right.", props="All the grass leans toward him."),
 "1.2": dict(shape="narrow strip", size=[1536, 448], place=None, look=CLOSE, refs=dict(S="shade-grim"),
  beat="His eyes get used to the day, and find something to want.", repeats="No hand this time: 0.4 had it. The whole strip is his eyes.", clear="",
  camera="Extreme close-up, a very wide narrow strip: only the eyes, the brows and the bridge of the nose of {S}, filling the whole width of the picture, seen from straight in front.",
  body="Loose black curls blow across his forehead. His hands are not in the picture.",
  face="Both dark brown eyes are wide open now after squinting, with small black pupils, hungry, fixed on something far away. In each iris there is the tiny sharp reflection of a white city with a thin upright line of bright blue light. Heavy black brows, level. Hard noon sun on his skin.", props=""),
 "1.3": dict(shape="wide, the biggest on the page", size=[1472, 992], place="city", look=BACK, refs=dict(S="back-hand", P="pheme-back"),
  beat="There it is. He isn't alone.", repeats="From behind, and still. His hand is on the dog.", clear="",
  camera="Wide view from behind and a little above. The two figures stand low in the left third of the picture, waist-deep in grass; the far city is on the right.",
  body="{S}, in the pose of <ref_image_1>, stands with his back to us, his weight on his right leg, leaning on his {staff}, which he holds in his right hand. At his left side, on the left of the picture, {P} stands with her back to us, her head as high as his belt, and his left hand rests on the top of her head.",
  face="Both look at the city. No face is seen.", props="The wind draws long waves through the grass toward the city."),
 "2.1": dict(shape="wide", size=[1472, 752], place="jar", look=FRONT, refs=dict(S="stroll", P="pheme-side"),
  beat="He notices the jars, and doesn't ask.", repeats="Walking toward us, staff across his shoulders. 1.3 was still, and from behind.", clear="",
  camera="Wide view at eye level. The figures are on the left, full length, walking along a path between two rows of tiny pots; the hut-sized jar lies further back on the right.",
  body="{S}, in the pose of <ref_image_1>, strolls toward us in a long loose stride, his {staff} lying across the back of his shoulders with his wrists hung over it. Beside him, a step ahead, {P} trots to the right with one front paw lifted and her nose down toward the pots.",
  face="His head is turned down to the left and his lowered eyes rest on the tiny pots beside his boots. Lips closed, no smile.", props="The pots reach only to his ankles."),
 "2.2": dict(shape="strip", size=[1472, 480], place="jar", look="", refs=dict(P="pheme-side", boots="stroll"),
  beat="She knows what's in them.", repeats="Ground level, and no people but a pair of boots.", clear="",
  camera="Very low close view at ground level, a wide strip. Three tiny lidded clay pots stand in a row in the foreground, half buried.",
  body="From the left {P} stretches her long narrow head down into the picture, seen in profile, facing right, only her head, neck and front paws in the picture, and touches the lid of one pot with her nose. Behind her, out of focus, the gold patterned hem of a long white pleated coat and two brown boots, standing still, those in <ref_image_2>, cut off by the top of the picture at the shin.",
  face="Her ears hang forward round the pot. Her amber eye is soft and sad.", props="Far back on the right, the big jar. One thin jointed crab leg has come out of its black mouth and stands on the earth."),
 "2.3": dict(shape="wide, half the page", size=[1472, 1040], place="jar", look="", refs=dict(D="crab-rise", L="lantern"), rough="rough-2.3b",
  beat="The jar stands up.", repeats="The first time anything is bigger than he is.", clear="",
  camera="Extreme low view from the ground between the tiny pots, looking up. The creature towers over us and fills the picture, black against the white noon sky.",
  body="{D} towers over us on its long jointed legs, in a new pose. All its legs come out of the jar's mouth, under the old man. In the near foreground on the left one huge leg stabs into the red earth beside us. The gigantic claw swings out over our heads at the top of the picture, and {L} dangles from its tip. Red dust and clods rain down off the jar. Round its feet stand straight rows of tiny lidded pots, each no bigger than the tip of one leg, none of them broken; there are no big pots. One round loop handle stands up on top of the jar, and the rim has a jagged black crack.",
  face="The old man leans out of the black mouth of the jar and looks down straight at us with pale wide eyes, mouth closed.", props="Deep hatched shadow under the jar."),
 "3.1": dict(shape="wide", size=[1472, 928], place="jar", look=SIDE, refs=dict(S="recoil", D="crab-side", L="lantern"),
  beat="Held up to the light, like a coin.", repeats="Side on, and he leans back for the first time.", clear="both top corners, and sky above",
  camera="Side view at eye level, the two of them face to face. The young man is on the left, seen from the knees up; the crab fills the right half and is cut off by the right edge.",
  body="{S}, in the pose of <ref_image_1>, faces right. His weight is on his back foot and his shoulders are tipped away from the lantern, his chin drawn in, his right hand round his {staff}. Facing him, {D}, in the pose of <ref_image_2>, reaches its gigantic claw out to the left and holds {L} by its ring right in front of the young man's nose. The old man leans far out of the jar behind it, in profile, facing left.",
  face="The young man has one eyebrow raised, lips closed. The old man's eyes are wide, his mouth closed.", props="The small lantern hangs exactly between the two faces."),
 "3.2": dict(shape="half", size=[1024, 800], place=None, look="", refs=dict(D="old-face", L="lantern"),
  beat="He looks. It takes a whole panel.", repeats="The only face on the page that fills its panel.", clear="",
  camera="Extreme close-up.",
  body="Only the face of the old man from <ref_image_0>, " + OLDMAN + ", and close in front of it, on the left, large and cut off by the edge, one dusty glass pane and the iron frame of {L}. He looks at us through the empty glass: one eye is seen through the pane, the other beside it.",
  face="His pale grey eyes look straight at us, patient, searching, merciless. Mouth closed.", props="Behind him, black."),
 "3.3": dict(shape="half", size=[1024, 800], place=None, look=CLOSE, refs=dict(S="../seeker-faces/refs/face-stung.png", L="lantern"),
  beat="Nobody has ever told him no so fast.", repeats="His face, seen past the lantern as it goes down.", clear="top left",
  camera="Close view of the head and shoulders of {S}, on the right of the picture, turned three-quarters to the left, with empty pale teal sky behind him. His head is upright and level, not tilted.",
  body="In the top left corner, cut off by the top edge, the tip of a gigantic dusty dark rust-brown crab claw reaches down into the picture from above, and {L} hangs from it by its ring, at the height of his chin. The claw belongs to somebody outside the picture. Under the lantern there is only empty sky. His own arms hang down, out of the picture.",
  face="Exactly the face, the expression and the angle of the head in <ref_image_0>: somebody has just told him no, and it has gone in. His eyes stare to the left, past the lantern, at somebody in front of him. No smile, no anger. Calm air, nothing flies around him.", props=""),
 "3.4": dict(shape="wide", size=[1472, 768], place="jar", look="", refs=dict(D="crab-bow", P="pheme-sit", L="lantern"),
  beat="One dog to another.", repeats="Everything is low. The Seeker isn't in it.", clear="top left and top middle",
  camera="Wide side view from close to the ground.",
  body="On the right {D}, in the pose of <ref_image_1>, has folded its front legs and bowed down, so that the rim of the jar nearly touches the earth. Its gigantic claw lies along the ground and holds {L} up in front of {P}, who sits upright and still on the left, in side view, facing right.",
  face="The old man leans low out of the jar with his head bowed deeply to her and one bony hand on his chest. She looks back at him calmly.", props="She is an ordinary dog and the jar is as big as a hut: the jar towers over both of them, and the top of her head comes up only to the old man's bowed face. The lantern stands between them, small, six-sided and round-roofed, without a flame."),
 "4.1": dict(shape="wide, big", size=[1472, 976], place="pots", look=FRONT, refs=dict(S="arms-wide", face="seeker-sincere"),
  beat="He knows what he looks like.", repeats="Open and from below. 3.1 was closed and side on.", clear="top right",
  camera="Low view from below, from the knees up. He stands in the right half of the picture; far behind him on the left the small white city and its thread of blue light stand on the horizon.",
  body="{S}, in the pose of <ref_image_1>, throws both arms wide like an actor taking the stage. His right fist, on the left of the picture, holds his {staff} out away from him, and its top points back at the far city. His left hand, on the right of the picture, is open and empty, palm up. His cape swings out behind him.",
  face="His face is the face in <ref_image_2>: head tilted, a proud lazy half smile with closed lips, one eyebrow raised.", props=""),
 "4.2": dict(shape="strip", size=[1536, 432], place=None, look="", refs=dict(D="old-face", jar="crab-side"),
  beat="He has already been there to look.", repeats="The old man from the side, looking away. 3.2 was straight on.", clear="right half",
  camera="A wide strip. His whole head, from the top of his hair to the end of his beard, is inside the picture, left of the middle, with air above it. The whole right half is empty pale teal sky.",
  body="The head and one bony shoulder of the old man from <ref_image_0>, " + OLDMAN + ", in strict profile, facing right, leaning out of the black mouth of his huge terracotta jar, the one in <ref_image_1>. The thick cracked rim of the jar stands behind his shoulder at the left edge, taller than the picture.",
  face="He isn't looking at us: his pale eyes look far away to the right, at the horizon, tired, without hope and without anger. His mouth is a little open, speaking. The wind moves his beard.", props="A thin cold blue light lies along the edge of his nose and brow."),
 "4.3": dict(shape="wide, big", size=[1472, 880], place="jar", look=BACK, refs=dict(S="shoulder", P="pheme-sit", D="crab-side"),
  beat="Conversation over.", repeats="Over his shoulder, and the giant is a jar again.", clear="",
  camera="Wide view from behind the young man, who stands large in the left foreground, full length; the jar lies further back on the right.",
  body="{S}, in the pose of <ref_image_1>, stands with his back to us, one boot crossed over the other, his right hand on his hip, his {staff} over his left shoulder like a fishing rod. Beside him, on his right, {P} sits and looks back up at him. Ahead of them the hut-sized jar from <ref_image_3> has sunk down on the earth again, and the last of the crab is being pulled in: only two rust-brown leg tips and the end of the gigantic claw still stick out of its black mouth, drawing a small dark six-sided unlit lantern in after it.",
  face="We see only the edge of the young man's cheek. The old man is gone in the dark.", props="Dust settles round the jar."),
}
ORDER = list(CARDS)
def refs_of(c): return ([c["place"]] if c["place"] else []) + list(c["refs"].values()) + ([c["rough"]] if "rough" in c else [])
def job(k, seeds):
    c = CARDS[k]; refs = refs_of(c); at = {t: i + bool(c["place"]) for i, t in enumerate(c["refs"])}
    r = lambda t: f" from <ref_image_{at[t]}>" if t in at else ""
    body = " ".join(x for x in (c["camera"], c["body"], c["face"], c["props"]) if x).replace("{staff}", STAFF)
    for mark, long, short in (("{S}", "the young man{r} (" + c["look"] + ")", "the young man"), ("{P}", PHEME, "the dog"), ("{D}", CRAB, "the crab"), ("{L}", LANTERN, "the lantern")):
        body = body.replace(mark, long.replace("{r}", r(mark[1])), 1).replace(mark, short)
    body = ". ".join(s[:1].upper()+s[1:] for s in body.split(". "))
    place = f"The place is exactly the one in <ref_image_0>: {PLACE[c['place']]}. " if c["place"] else ""
    if "rough" in c: place = (f"The staging is exactly that of the grey sketch in <ref_image_{len(refs)-1}>: the same steep camera from the ground, and the same position, size and pose of the legs, the claw, the lantern, the jar and the old man. "
        "The sketch is only a blurred layout without colours or details; those come only from the other reference pictures. Draw everything sharp. ") + place
    return dict(name=k, model="flux3", size=c["size"], seeds=seeds, refs=refs, prompt=STYLE+LIGHT+place+body+END)
def cards():
    print("# Shot cards: the opening of chapter 1\n\n**By:** Opus5.6-b, 1 Jan 2027. Made by `shots.py cards` from the cards in [shots.py](shots.py), which also makes the prompts, so change them there. "
          "The fields are explained in [the guide](../GUIDE.md#2-the-shot-card). `{S}` is the Seeker, `{P}` Pheme, `{D}` Diogenes, `{L}` the lantern.\n")
    for k in ORDER:
        c = CARDS[k]; print(f"## {k}\n| | |\n|---|---|")
        for n, v in (("Shape", f"{c['shape']}, {c['size'][0]} x {c['size'][1]}"), ("Beat", c["beat"]), ("Differs", c["repeats"]), ("Place", c["place"] or "none"), ("Camera", c["camera"]), ("Body", c["body"]), ("Face", c["face"]), ("Props and light", c["props"]), ("Keep clear", c["clear"]), ("References", ", ".join(refs_of(c)) + (" (grey layout)" if "rough" in c else ""))):
            if v: print(f"| **{n}** | {v.replace('{staff}', 'staff')} |")
        print()
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "cards": cards()
    else:
        ks = ORDER if sys.argv[1] == "all" else [k for k in ORDER if k[0] == sys.argv[1][1]] if sys.argv[1][0] == "p" else sys.argv[1].split(",")
        print(json.dumps([job(k, [int(s) for s in sys.argv[2].split(",")]) for k in ks], indent=1))
