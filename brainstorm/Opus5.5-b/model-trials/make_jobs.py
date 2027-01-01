"""Write the job lists for the trials, from the panels Opus5.6-b drew and picked for the opening of chapter 1.
Usage: python make_jobs.py   (writes jobs/*.json next to this file)"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OPEN = "brainstorm/Opus5.6-b/art-trials/ch01-opening-2"
SRC = os.path.join(HERE, "..", "..", "..", OPEN)


def ref(r):
    """A reference name from Opus5.6-b's jobs, as a path from the repository root."""
    if os.path.exists(os.path.join(SRC, "refs", r + ".png")):
        return f"{OPEN}/refs/{r}.png"
    return os.path.normpath(f"{OPEN}/{r}").replace("\\", "/")


def their_jobs():
    picks = json.load(open(os.path.join(SRC, "picks.json"), encoding="utf-8"))
    jobs = {}
    for f in sorted(os.listdir(os.path.join(SRC, "jobs"))):
        for j in json.load(open(os.path.join(SRC, "jobs", f), encoding="utf-8")):
            jobs[j["name"]] = j
    out = {}
    for panel, pick in picks.items():
        if isinstance(pick, str) and "_flux3_s" in pick:
            j = jobs[os.path.basename(pick).split("_flux3_")[0]]
            out[panel] = dict(prompt=j["prompt"], size=j["size"], refs=[ref(r) for r in j["refs"]],
                              seed=int(pick.rsplit("_s", 1)[1][:-4]), pick=f"{OPEN}/{pick}", **({"mp": j["mp"]} if "mp" in j else {}))
    return out


P = their_jobs()


def flux(panel, tag, seeds=None, **kw):
    p = P[panel]
    return dict(name=f"{panel}-{tag}", kind="flux3", prompt=p["prompt"], size=p["size"], refs=p["refs"],
                seeds=seeds or [p["seed"]], **({"mp": p["mp"]} if "mp" in p else {}), **kw)


def write(name, jobs):
    os.makedirs(os.path.join(HERE, "jobs"), exist_ok=True)
    with open(os.path.join(HERE, "jobs", name + ".json"), "w", encoding="utf-8") as f:
        json.dump(jobs, f, indent=1, ensure_ascii=False)
    print(name, len(jobs), "jobs")


# 1. The same six panels, the same seeds, on three builds of FLUX 3 Klein. Only the model file changes.
SIX = ["1.1", "2.1", "3.1", "3.2", "3.4", "4.1"]
write("quant", [flux(p, v, variant=v) for v in ("bf16", "int8", "nvfp4") for p in SIX])

# 2. The prompt upsampler, on two panels, with two seeds each, against the same seeds without it.
write("upsample", [flux(p, f"{v}-{u}", seeds=[1, 2], variant=v, upsample=(u == "up"))
                   for p in ("3.1", "3.4") for v in ("int8",) for u in ("plain", "up")])

# 3. Boxes: 3.4, where Pheme came out too big and the lantern stood on the ground.
#    [ymin, xmin, ymax, xmax] in thousandths of the picture.
BOXES_34 = [
    ["the hut-sized terracotta wine jar lying on its side, its mouth facing left", [130, 470, 900, 1000]],
    ["the starved old man leaning out of the jar's mouth, head bowed low", [300, 420, 620, 640]],
    ["the tall slender sighthound sitting upright in side view, facing right; the top of her head is level with the old man's bowed face", [380, 120, 900, 330]],
    ["the crab's gigantic claw lying along the ground, reaching left towards the dog", [640, 330, 880, 620]],
    ["the small six-sided iron lantern, held by its ring in the tip of the claw", [560, 330, 760, 420]],
]
write("layout", [flux("3.4", f"int8-{b}", seeds=[1, 2, 3], variant="int8", **({"boxes": BOXES_34} if b == "boxes" else {}))
                 for b in ("plain", "boxes")])

# 4. Mending finished panels: Qwen-Image-Edit-2511 against FLUX 3 Klein doing the same edit.
KEEP = " Keep everything else in the picture exactly as it is: the same ink line, colours, faces, poses and framing."
MEND = {
    "3.1": ("lantern", [P["3.1"]["pick"], ref("lantern")],
            "The small six-sided iron lantern must hang from the crab's gigantic claw: the two pincers at the tip of the claw "
            "close round the ring on top of the lantern, and the lantern dangles below the claw, in the air between the two faces. "
            "It no longer stands on top of the claw."),
    "2.3": ("rim", [P["2.3"]["pick"]],
            "Remove the old man's grey robe and bony arm that show below the round black mouth of the jar: there the jar is solid "
            "cracked terracotta clay, the same as the rest of its wall. The old man shows only inside the dark round mouth, from the chest up."),
    "3.4": ("small-dog", [P["3.4"]["pick"]],
            "Make the sitting dog on the left smaller, so that the top of her head is level with the old man's bowed face, and move "
            "the small lantern from the ground into the tip of the crab's gigantic claw, held up by its ring between the dog and the old man."),
}
jobs = []
for panel, (tag, refs, text) in MEND.items():
    w, h = P[panel]["size"]
    jobs.append(dict(name=f"{panel}-{tag}-qwen", kind="qwen", prompt=text + KEEP, refs=refs, seeds=[1, 2, 3]))
    fl = " ".join(f"<ref_image_{i}>" for i in range(len(refs)))
    jobs.append(dict(name=f"{panel}-{tag}-flux3", kind="flux3", variant="int8", size=[w, h], refs=refs, seeds=[1, 2, 3],
                     prompt=f"Edit <ref_image_0>. " + text + (" The lantern is the one in <ref_image_1>." if len(refs) > 1 else "") + KEEP))
write("mend", jobs)

# 5. Upscaling finished panels to twice their size.
UP = ["3.1", "3.2", "2.3"]
write("upscale", [dict(name=f"{p}-{k}", kind=("lanczos" if k == "lanczos" else "seedvr2"), refs=[P[p]["pick"]], scale=2.0,
                       **({} if k == "lanczos" else {"size": k}), seeds=[1]) for p in UP for k in ("lanczos", "3b", "7b")])
