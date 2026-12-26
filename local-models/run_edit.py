import json, os, sys, urllib.request, urllib.error
from models import klein4b
from run_trial import API, render

def upload(path):
    mark, name = "----comic-trial", os.path.basename(path)
    with open(path, "rb") as f:
        data = f.read()
    body = (f'--{mark}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n'
            f'--{mark}\r\nContent-Disposition: form-data; name="image"; filename="{name}"\r\n'
            f'Content-Type: image/png\r\n\r\n').encode() + data + f"\r\n--{mark}--\r\n".encode()
    req = urllib.request.Request(API + "/upload/image", data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={mark}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())["name"]

rnd = json.load(open(sys.argv[1], encoding="utf-8"))
outdir = sys.argv[2]
for seed in rnd["seeds"]:
    for item in rnd["items"]:
        if "ref" not in item:
            continue
        w, h = item["size"]
        name = f"{item['id']}_klein4b-edit_s{seed}"
        out = os.path.join(outdir, name + ".png")
        if os.path.exists(out):
            continue
        g = klein4b(" ".join([rnd["edit_style"], item["edit"], item["framing"]]), seed, w, h, name)
        g["img"] = {"class_type": "LoadImage", "inputs": {"image": upload(os.path.join(outdir, f"{item['ref']}_s{seed}.png"))}}
        g["enc"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["img", 0], "vae": ["vae", 0]}}
        for cond, ref in (("pos", "rpos"), ("neg", "rneg")):
            g[ref] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": [cond, 0], "latent": ["enc", 0]}}
        g["guide"]["inputs"].update(positive=["rpos", 0], negative=["rneg", 0])
        try:
            print(name, round(render(g, out), 1), flush=True)
        except urllib.error.HTTPError as e:
            print("ERROR", name, e.read().decode(errors="replace")[:1500], flush=True)
        except (RuntimeError, OSError, KeyError) as e:
            print("ERROR", name, repr(e)[:1500], flush=True)
