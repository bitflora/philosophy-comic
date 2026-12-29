"""python build.py METHOD MODEL PANELS SEEDS > jobs/x.json     PANELS is a comma list or 'all'.  METHODs:
  words   no reference pictures
  kit     the empty place, then one picture per person, in the pose nearest to the panel
  cast    the empty place, then ONE picture of everybody at true size (for Krea 2 Edit, which takes two)
  greycast the grey rough and the cast picture (again for Krea 2 Edit)
  greylay a blurred grey rough of the panel (out/roughs/<panel>g.png) for the staging, then the kit
Add '+noact' to the method to leave the speed-line wording out, '+lean' to leave out the extra picture of the mask (FLUX.2 Klein pastes it in as a second head)."""
import json, os, sys
from PIL import Image
from cast import *
from panels import PANELS, BIG, ACT
HERE = os.path.dirname(os.path.abspath(__file__)); R = lambda n: os.path.join(HERE, "refs", n+".png")
END = " Deadly serious mood. Each person appears only once. No text, no lettering, no speech balloons, no border."
KIND = lambda n: "S" if n.startswith("seeker") else "O" if n == "plato-old" else "P" if n.startswith("plato") else "place"
TALL = {"S": .5, "P": 1.0, "O": .5}
ref = lambda model, i: f"<ref_image_{i}>" if model == "flux3" else f"image {i+1}"
def trim(n):
    im = Image.open(R(n)).convert("RGB"); g = im.convert("L").point(lambda v: 255 if v < 190 else 0); return im.crop(g.getbbox())
def cast(who):
    name = "cast-"+"+".join(who)
    if not os.path.exists(R(name)):
        ims = []
        for w in who:
            im = trim(w); h = 700 if "face" in w else int(1100*(TALL[KIND(w)] if len(who) > 1 else 1)); ims.append(im.resize((round(im.width*h/im.height), h), Image.LANCZOS))
        s = Image.new("RGB", (sum(i.width+60 for i in ims)+60, 1180), (247, 240, 226)); x = 60
        for i in ims: s.paste(i, (x, 1140-i.height)); x += i.width+60
        s.save(R(name))
    return name
def job(key, method, model, seeds):
    method, *flags = method.split("+"); q = PANELS[key]; refs, tag, scene = [], {}, ""
    who = [w for w in q["who"] if "lean" not in flags or not (w == "plato-face0" and len(q["who"]) > 1)]
    if method in ("greylay", "greycast"): refs.append(f"out/roughs/{key}g.png"); scene = f"The staging is exactly that of the grey sketch in {ref(model, 0)}: the same camera, poses, and position and size of every figure. The sketch has no colours, faces or clothes; those come only from the other reference pictures. "
    if method in ("kit", "greylay"):
        if q["place"]: tag["place"] = len(refs); refs.append(q["place"])
        for w in who: tag.setdefault(KIND(w), []).append(len(refs)); refs.append(w)
    if method in ("kit", "greylay") and q.get("hold"): h = len(refs); refs.append(q["hold"]); tag.setdefault("P", [h]); tag.setdefault("S", [h]); scene += f"The two bodies, their sizes and their grip on each other are exactly those in {ref(model, h)}. "
    if method == "cast" and q.get("hold"):
        h = len(refs)+bool(q["place"])
        if q["place"]: tag["place"] = 0; refs.append(q["place"])
        refs.append(q["hold"]); tag["P"] = tag["S"] = [h]; scene += f"The two bodies, their sizes and their grip on each other are exactly those in {ref(model, h)}. "
    elif method in ("cast", "greycast"):
        if q["place"] and method == "cast": tag["place"] = len(refs); refs.append(q["place"])
        for w in who: tag.setdefault(KIND(w), []).append(len(refs))
        refs.append(cast(who))
    t = lambda k: f" from {ref(model, tag[k][0])}" if k in tag else ""
    body = q["text"]
    for mark, long, short in (("S", SEEKER_CLOSE if q.get("close") else SEEKER, "the young man"), ("P", PLATO_CLOSE if q.get("close") else PLATO, "the giant"), ("O", OLD, "the old man")):
        body = body.replace("{%s}" % mark, long.format(r=t(mark)), 1).replace("{%s}" % mark, short)
    body = ". ".join(s[:1].upper()+s[1:] for s in body.split(". "))
    for k, n in (("P", "The giant's"), ("S", "The young man's")):
        if len(tag.get(k, [])) > 1 and tag[k][1] != tag[k][0]: body += f" {n} head is the head in {ref(model, tag[k][1])}."
    if q["place"]: scene = (f"The place is the one in {ref(model, tag['place'])}: " if "place" in tag else "The place: ") + SQUARE + ". " + scene
    if method != "words": END2 = " Same faces, clothes, colours and ink line as in the reference pictures, but in new poses." + END
    else: END2 = END
    p = STYLE + NIGHT + scene + body + (BIG if q.get("big") else "") + (ACT if q.get("act") and "noact" not in flags else "") + END2
    j = dict(name=f"{key}-{method}{''.join('-'+f for f in flags)}", model=model, prompt=p, size=q["size"], seeds=seeds, refs=refs)
    if model == "krea2-edit": j.update(place="beside (right of target)", boost=1.0)
    return j
if __name__ == "__main__":
    m, model, keys, seeds = sys.argv[1:5]; seeds = [int(s) for s in seeds.split(",")]
    print(json.dumps([job(k, m, model, seeds) for k in (PANELS if keys == "all" else keys.split(","))], indent=1))
