"""The FLUX 3 pages again with the final Seeker (D45) and loaf-sized jars. Same method as 'kit' in build.py: the empty place, then one picture per person and prop.
python final.py PANELS SEEDS > jobs/final.json"""
import json, sys
import build as B
from panels import PANELS as OLD
LOOK = ("black curly hair tied at the nape with a purple cord, gold hoop earring, faded purple scarf, ankle-length white pleated coat with gold trim and a gold patterned hem, white belt, "
        "ragged patchwork cape of leopard hide, red, blue and black cloth on his left shoulder only, bare white right shoulder and white right sleeve, brown boots, a plain knotty wooden staff with nothing hanging from it")
SIDE = f"the young man{{r}} ({LOOK}. We see his right side: the white sleeve and the boxy brown satchel at his right hip; the cape shows only as torn strips behind his back)"
FRONT = f"the young man{{r}} ({LOOK}, black front panel with two columns of gold buttons, satchel at his right hip, one brown book on a dark metal chain at his left hip)"
BACK = f"the young man{{r}} ({LOOK}. From behind, the cape covers only the left half of his back, on the left of the picture; the right half is plain white coat. Staff in his right hand, on the right of the picture)"
HEAD = "the young man{r} (black curly hair tied with a purple cord, gold hoop earring, faded purple scarf, white coat with a gold collar, leopard hide on his left shoulder only, on the right of the picture)"
B.PLACE["jar"] = ("an empty red waste where one old clay jar as big as a hut lies on its side, with long straight rows of tiny lidded clay pots half buried around it. "
                  "The tiny pots are ankle-high, no bigger than a loaf of bread, and never reach higher than a man's ankle")
N = {k: dict(v) for k, v in OLD.items()}
def put(k, look, who, **kw): N[k].update(look=look, who=who, **kw)
put("1.1", SIDE, ["walk", "pheme"])
put("1.2", HEAD, ["shade"], text="Very wide, low close-up of the head of {S}, his whole face from forehead to chin inside the picture, a little right of the middle, empty sky on both sides. He shades his eyes against white noon light: his right hand is raised to his brow like the peak of a cap, palm down, fingers straight and together, and throws a hard band of shadow across both eyes. His dark eyes are narrowed, fixed on something far away to the left. Hungry, proud, serious, lips closed. Behind him only empty pale bleached teal sky.")
put("1.3", BACK, ["seeker-back2", "pheme"])
put("2.1", SIDE, ["walk", "pheme"], text="Wide view. {S} trudges to the right along a row of tiny clay pots, in side view. His head is turned down and his lowered eyes look at the tiny pots beside his boots, which reach only to his ankles. {P} follows at his heel. The hut-sized jar lies on its side further back on the right.")
put("2.2", FRONT, ["pheme", "seeker"], text="Low close view at ground level. {P} lowers her nose to one tiny lidded clay pot, smaller than her head and half buried in the red ground, and sniffs it gently. More tiny pots in a straight row behind it. Beside her stands {S}, cut off by the top of the picture at the knee: only the gold patterned hem of his long white pleated coat, his two brown boots and the foot of his staff are in the picture.")
put("2.3", "", ["diogenes", "lantern"])
put("2.4", SIDE, ["stand", "diogenes", "lantern"])
put("3.2", "", ["diogenes", "lantern", "pheme"])
put("3.3", FRONT, ["arms", "seeker-sincere"])
put("3.4", SIDE, ["diogenes", "stand", "pheme"])
# second round, after looking at the first
put("1.2", HEAD, ["shade"], text=N["1.2"]["text"].replace("Hungry, proud, serious, lips closed.", "His mouth is a straight, hard, closed line with the corners turned down, no smile at all. Grim, hungry, serious."))
N["2.4"]["text"] = N["2.4"]["text"].replace("facing right, one eyebrow raised.", "facing right, one eyebrow raised, his right hand gripping his tall knotty wooden staff, which stands upright close in front of his chest.")
put("3.1", "", ["diogenes-face", "lantern"], text=N["3.1"]["text"].replace("His pale unblinking eyes look", "His unblinking eyes have clear steel-grey irises with a dark rim and large black pupils. They look"))
N["3.2"]["text"] += " Her back end is round and smooth: she has no tail, only a tiny fluffy stump. The tiny pots stand in rows behind them; the ground in front of them is empty."
put("3.4", SIDE, ["climb", "stand", "pheme"], text="Wide view. On the right the old man climbs into the round black mouth of the hut-sized clay jar, exactly as in <ref_image_1>: seen from behind, stepping in over the rim, head bent into the dark, ragged grey-brown cloak, bare legs and bare feet, the dark unlit lantern hanging from his hand. On the left, far from him, {S} stands still in side view and looks after him. {P} sits at his feet. Rows of tiny clay pots between them.")
MEN = ("walk", "stand", "arms", "shade", "seeker", "seeker-back2")
def job(k, seeds):
    q = N[k]; refs, tag = [], {}
    if q["place"]: tag["place"] = 0; refs.append({"jar": "place-jar2"}.get(q["place"], "place-"+q["place"]))
    for w in q["who"]: tag[w] = len(refs); refs.append(B.FILE.get(w, w))
    t = lambda *n: next((f" from <ref_image_{tag[x]}>" for x in n if x in tag), "")
    body = q["text"]
    for mark, long, short, names in (("{S}", q.get("look", ""), "the young man", MEN), ("{P}", B.PHEME, "the dog", ("pheme",)), ("{D}", B.DIOG, "the old man", ("diogenes", "diogenes-face"))):
        body = body.replace(mark, "\0", 1).replace(mark, short).replace("\0", long.replace("{r}", t(*names)))
    body = ". ".join(s[:1].upper()+s[1:] for s in body.split(". "))
    if "lantern" in tag: body += f" The lantern is the one in <ref_image_{tag['lantern']}>."
    if "seeker-sincere" in tag: body += f" His face is the face in <ref_image_{tag['seeker-sincere']}>."
    scene = f"The place is exactly the one in <ref_image_0>: {B.PLACE[q['place']]}. " if q["place"] else ""
    return dict(name=k+"-final", model="flux3", size=q["size"], seeds=seeds, refs=refs, prompt=B.STYLE+B.LIGHT+scene+body+" Same faces, clothes, colours and ink line as in the reference pictures. Each person appears only once."+B.END)
if __name__ == "__main__":
    keys = [k for k in N if k != "3.1"] if sys.argv[1] == "all" else sys.argv[1].split(",")
    print(json.dumps([job(k, [int(s) for s in sys.argv[2].split(",")]) for k in keys], indent=1))
