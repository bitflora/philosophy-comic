"""Send one round of prompts to a running ComfyUI and save the pictures, model by model.
Usage: python run_trial.py round1.json OUTDIR [--models zimage,klein4b,krea2] [--limit N]
A model named in EDITORS (klein4b-edit) redraws the character from an earlier picture in OUTDIR.
Files that already exist are skipped, so it is safe to run again. Standard library only.
"""
import argparse, json, os, sys, time, urllib.parse, urllib.request, urllib.error
from models import EDITORS, MODELS

API = "http://127.0.0.1:8188"

def call(path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

def upload(path):
    """Put a picture in ComfyUI's input folder and return its name there."""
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

def build(model, item, rnd, seed, w, h, name, outdir):
    if model in EDITORS:  # redraw the character from an earlier picture: item["ref"] = "<item id>_<model>"
        image = upload(os.path.join(outdir, f"{item['ref']}_s{seed}.png"))
        prompt = " ".join([rnd["edit_style"], item["edit"], item.get("framing", rnd["framing"])])
        return EDITORS[model](prompt, seed, w, h, name, image)
    prompt = " ".join([rnd["style"], item["prompt"], item.get("framing", rnd["framing"])])
    return MODELS[model](prompt, seed, w, h, name)

def render(graph, out, limit_s=900):
    pid = json.loads(call("/prompt", {"prompt": graph}))["prompt_id"]
    t = time.time()
    while time.time() - t < limit_s:
        h = json.loads(call(f"/history/{pid}")).get(pid)
        if h:
            if h["status"]["status_str"] != "success":
                raise RuntimeError(json.dumps(h["status"])[-1500:])
            im = h["outputs"]["save"]["images"][0]
            q = urllib.parse.urlencode({k: im[k] for k in ("filename", "subfolder", "type")})
            with open(out, "wb") as f:
                f.write(call("/view?" + q))
            return time.time() - t
        time.sleep(0.5)
    raise RuntimeError("timed out")

def main():
    a = argparse.ArgumentParser()
    a.add_argument("round"); a.add_argument("outdir")
    a.add_argument("--models", default=",".join(MODELS)); a.add_argument("--limit", type=int, default=0)
    a = a.parse_args()
    rnd = json.load(open(a.round, encoding="utf-8"))
    os.makedirs(a.outdir, exist_ok=True)
    log, failed = open(os.path.join(a.outdir, "log.jsonl"), "a", encoding="utf-8"), 0
    for m in a.models.split(","):
        done = 0
        for seed in rnd["seeds"]:
            for item in rnd["items"]:
                if m in EDITORS and "ref" not in item:
                    continue
                if a.limit and done >= a.limit:
                    break
                done += 1
                w, h = item.get("size", rnd["size"])
                name = f"{item['id']}_{m}_s{seed}"
                out = os.path.join(a.outdir, name + ".png")
                if os.path.exists(out):
                    continue
                rec = {"name": name, "model": m, "seed": seed, "size": [w, h]}
                try:
                    rec["seconds"] = round(render(build(m, item, rnd, seed, w, h, name, a.outdir), out), 1)
                except urllib.error.HTTPError as e:
                    rec["error"] = e.read().decode(errors="replace")[:1500]; failed += 1
                except (RuntimeError, OSError, KeyError) as e:
                    rec["error"] = repr(e)[:1500]; failed += 1
                print(json.dumps(rec), flush=True)
                log.write(json.dumps(rec) + "\n"); log.flush()
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
