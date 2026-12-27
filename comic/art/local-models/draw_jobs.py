"""Draw a list of pictures with a running ComfyUI, each from words and up to a few reference pictures.
Usage: python draw_jobs.py jobs.json OUTDIR
Each job: {"name", "model": krea2|zimage|klein4b|krea2-edit|flux3, "prompt", "size": [w, h], "seeds": [..], "refs": [paths from this folder; {seed} is filled in]}
References work with klein4b and flux3 (up to 10) and krea2-edit (one or two; optional "boost" and "place"). Existing files are skipped. Standard library only; uses models.py and run_trial.py.
"""
import json, os, sys, urllib.error, urllib.request
from models import MODELS, flux3, krea2_edit
from run_trial import API, render

HERE = os.path.dirname(os.path.abspath(__file__))

def upload(path):
    mark, name = "----comic-job", os.path.basename(path)
    with open(path, "rb") as f:
        data = f.read()
    body = (f'--{mark}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n'
            f'--{mark}\r\nContent-Disposition: form-data; name="image"; filename="{name}"\r\n'
            f'Content-Type: image/png\r\n\r\n').encode() + data + f"\r\n--{mark}--\r\n".encode()
    req = urllib.request.Request(API + "/upload/image", data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={mark}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())["name"]

def graph(job, seed, name):
    w, h = job["size"]
    if job["model"] in ("krea2-edit", "flux3"):
        files = [upload(os.path.join(HERE, r.replace("{seed}", str(seed)))) for r in job.get("refs", [])]
        if job["model"] == "flux3":
            return flux3(job["prompt"], seed, w, h, name, files)
        return krea2_edit(job["prompt"], seed, w, h, name, files, **{k: job[k] for k in ("boost", "place") if k in job})
    g = MODELS[job["model"]](job["prompt"], seed, w, h, name)
    if job.get("refs") and job["model"] != "klein4b":
        raise ValueError("references need klein4b")
    pos, neg = ["pos", 0], ["neg", 0]
    for i, ref in enumerate(job.get("refs", [])):
        g[f"img{i}"] = {"class_type": "LoadImage", "inputs": {"image": upload(os.path.join(HERE, ref.replace("{seed}", str(seed))))}}
        g[f"enc{i}"] = {"class_type": "VAEEncode", "inputs": {"pixels": [f"img{i}", 0], "vae": ["vae", 0]}}
        g[f"p{i}"] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": pos, "latent": [f"enc{i}", 0]}}
        g[f"n{i}"] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": neg, "latent": [f"enc{i}", 0]}}
        pos, neg = [f"p{i}", 0], [f"n{i}", 0]
    if job.get("refs"):
        g["guide"]["inputs"].update(positive=pos, negative=neg)
    return g

def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        jobs = json.load(f)
    out, failed = sys.argv[2], 0
    os.makedirs(out, exist_ok=True)
    for job in sorted(jobs, key=lambda j: j["model"]):  # one model load each
        for seed in job["seeds"]:
            name = f"{job['name']}_s{seed}"
            path = os.path.join(out, name + ".png")
            if os.path.exists(path):
                continue
            try:
                print(name, round(render(graph(job, seed, name), path), 1), flush=True)
            except urllib.error.HTTPError as e:
                failed += 1; print("ERROR", name, e.read().decode(errors="replace")[:1500], flush=True)
            except (RuntimeError, OSError, KeyError, ValueError) as e:
                failed += 1; print("ERROR", name, repr(e)[:1500], flush=True)
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
