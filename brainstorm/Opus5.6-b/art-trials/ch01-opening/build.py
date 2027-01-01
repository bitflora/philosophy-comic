"""Turn panels.py into job lists. One wording per person, repeated word for word in every panel, is half of the consistency.
python build.py METHOD MODEL PANELS SEEDS > jobs.json      METHODs:
  words  no reference pictures at all
  kit    the empty place, then each person and prop, one picture each
  hybrid a Krea 2 Edit rough of the panel (out/roughs/<panel>.png) for the staging, then each person and prop for the design
  greylay the same with the rough blurred and turned grey (out/roughs/<panel>g.png), so that no costume can be copied from it
  cast   the empty place, then ONE picture with everybody in the panel side by side at their true sizes (for models that take two)
"""
import json, os, sys
from PIL import Image
from panels import PANELS
HERE = os.path.dirname(os.path.abspath(__file__)); R = lambda n: os.path.join(HERE, "refs", n + ".png")
STYLE = ("Full-colour seinen manga illustration, scratchy brown-black ink lines of varied weight, dense fine hatching, spotted blacks, "
         "muted earthy watercolour tones, a little paper grain. ")
LIGHT = "High noon, hard white sun straight overhead, very short shadows, cracked red-ochre ground, pale bleached teal sky. "
END = " Serious mood. No text, no lettering, no speech balloons, no border."
SEEKER = ("the young man{r} (black curly hair tied with a purple cord, gold earring, faded purple scarf, long white pleated coat with gold trim and gold embroidered hem, "
          "black front panel with two rows of brass buttons, white belt, ragged patchwork cape of leopard hide, red, blue and black cloth over one shoulder, "
          "brown satchel, book on a chain, brown boots, a plain knotty wooden staff with nothing hanging from it)")
SEEKER_CLOSE = ("the young man{r} (black curly hair tied with a purple cord, gold earring, faded purple scarf, white coat with gold trim, leopard hide on one shoulder)")
DIOG = ("the old man{r} (bald, sunburnt, lean, wild tangled grey-white beard, pale grey eyes with small black pupils, one ragged grey-brown cloak over his left shoulder, right shoulder and chest bare, bare feet)")
# Pheme follows decisions/reference/pheme (D51). Before 1 Jan 2027 she was Skia: knee-high, one amber eye and one white. The old job files keep that wording.
PHEME = ("the tall slender waist-high sighthound{r} (long narrow head, deep chest, long legs, blue-black coat sprinkled with tiny pale stars, white throat and chest, four white paws, "
         "very long silky feathered ears hanging down past her jaw, two amber-orange eyes, a thin purple cord knotted at her throat, a short bobbed stump of a tail)")
PLACE = {"cave": "a high dark red cliff on the left with one huge black cave mouth, and flat empty red waste on the right", "city": "an endless empty red waste with a small shining white city of temples, cubes and pyramids on a round hill at the far horizon",
         "jar": "an empty red waste where one old clay jar as big as a hut lies on its side, with long rows of small lidded clay jars, each the size of a loaf, half buried around it"}
HEIGHT = {"seeker": 1.0, "seeker-back": 1.0, "seeker-arms": 1.0, "seeker-face": 1.0, "seeker-side": 1.0, "diogenes": .95, "diogenes-face": 1.0, "pheme": .6, "lantern": .22}
FILE = {"pheme": "pheme-side"}     # the default pose. A panel's "dog" names another: pheme-back, pheme-quarter, pheme-sit, pheme-run. prep_pheme.py cuts them
def file(q, w): return q.get("dog", FILE["pheme"]) if w == "pheme" else FILE.get(w, w)

def ref(model, i): return f"<ref_image_{i}>" if model == "flux3" else f"image {i+1}"

def cast(q):
    """everybody in one picture, trimmed and at their true sizes"""
    who = q["who"]; name = "cast-" + "+".join(file(q, w) for w in who); p = R(name)
    if not os.path.exists(p):
        ims = []
        for w in who:
            im = Image.open(R(file(q, w))).convert("RGB"); g = im.convert("L").point(lambda v: 255 if v < 200 else 0)
            im = im.crop(g.getbbox()); h = 1100 if w.endswith("-face") else int(1100*HEIGHT[w]); ims.append(im.resize((round(im.width*h/im.height), h), Image.LANCZOS))
        W = sum(i.width+60 for i in ims)+60; s = Image.new("RGB", (W, 1180), (247, 240, 226)); x = 60
        for i in ims: s.paste(i, (x, 1140-i.height)); x += i.width+60
        s.save(p)
    return name

def job(key, method, model, seeds):
    q = PANELS[key]; refs, tag = [], {}
    if method in ("hybrid", "greylay"):
        tag["rough"] = 0; refs.append(f"out/roughs/{key}{'g' if method == 'greylay' else ''}.png")
        for w in q["who"]: tag[w] = len(refs); refs.append(file(q, w))
        if method == "greylay": tag["colour"] = len(refs); refs.append("place-" + q["place"])
    elif method != "words":
        if q["place"]: tag["place"] = 0; refs.append("place-" + q["place"])
        if method == "cast":
            for w in q["who"]: tag[w] = len(refs)
            refs.append(cast(q))
        else:
            for w in q["who"]: tag[w] = len(refs); refs.append(file(q, w))
    t = lambda *n: next((" from " + ref(model, tag[k]) for k in n if k in tag), "")
    body = q["text"].replace("{S}", "\0S\0").replace("{P}", "\0P\0").replace("{D}", "\0D\0")
    for mark, long, short, names in (("\0S\0", SEEKER_CLOSE if q.get("close") else SEEKER, "the young man", ("seeker", "seeker-back", "seeker-arms", "seeker-side", "seeker-face")), ("\0P\0", PHEME, "the dog", ("pheme",)), ("\0D\0", DIOG, "the old man", ("diogenes", "diogenes-face"))):
        first = body.find(mark)
        body = body.replace(mark, long.format(r=t(*names)), 1).replace(mark, short)
    body = ". ".join(s[:1].upper()+s[1:] for s in body.split(". "))
    if "lantern" in q["who"] and method != "words": body += f" The lantern is the one in {ref(model, tag['lantern'])}."
    if "seeker-face" in q["who"] and len(q["who"]) > 1 and method == "kit": body += f" His face is the face in {ref(model, tag['seeker-face'])}."
    scene = ""
    if q["place"]: scene = (f"The place is exactly the one in {ref(model, 0)}: " if "place" in tag else "The place: ") + PLACE[q["place"]] + ". "
    if method == "hybrid":
        scene = (f"The staging is exactly that of the rough sketch in {ref(model, 0)}: the same place, camera, poses, and position and size of every figure. "
                 "The sketch has the clothes, faces, lantern and dog wrong, so those are drawn anew from the other reference pictures. ")
    if method == "greylay":
        scene = (f"<ref_image_0> is only a blurred grey layout: it shows where each figure and thing stands, how big it is and its pose. Follow that layout, but draw everything sharp, in full colour and in full detail. The place: {PLACE[q['place']]}. "
                 f"All the colours of the place are those in {ref(model, tag['colour'])}: bright orange-red terracotta jars, red-orange ground, pale green-teal sky. "
                 "Every person, the dog, their clothes and the lantern come from the other reference pictures. ")
    keep = " Same faces, clothes, colours and ink line as in the reference pictures. Each person appears only once." if refs else " Each person appears only once."
    j = dict(name=f"{key}-{method}", model=model, prompt=STYLE+LIGHT+scene+body+keep+END, size=q["size"], seeds=seeds, refs=refs)
    if model == "krea2-edit": j.update(place="beside (right of target)", boost=1.0)
    return j

if __name__ == "__main__":
    method, model, keys, seeds = sys.argv[1:5]
    keys = list(PANELS) if keys == "all" else keys.split(",")
    print(json.dumps([job(k, method, model, [int(s) for s in seeds.split(",")]) for k in keys], indent=1))
