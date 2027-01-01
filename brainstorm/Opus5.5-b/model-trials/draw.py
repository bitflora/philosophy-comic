"""Run the trial jobs on the ComfyUI running on this PC. Standard library only; reads graphs.py.
Usage: python draw.py jobs.json OUTDIR [name filter]
Job: {"name", "kind": flux3|qwen|seedvr2|lanczos, "seeds": [..], ...}
  flux3:   "prompt", "size": [w, h], "refs": [...], "variant": bf16|int8|nvfp4, "upsample": bool, "boxes": [[desc, [ymin, xmin, ymax, xmax]]]
  qwen:    "prompt", "refs": [picture to edit, then up to two more], "lightning": bool
  seedvr2: "refs": [picture], "scale", "size": 3b|7b
Paths in "refs" are from the repository root. Existing files are skipped.
Each picture's seconds (ComfyUI's own), and the upsampled prompt if any, go to OUTDIR/log.jsonl."""
import hashlib, json, os, sys, time, urllib.parse, urllib.request
import graphs

API = "http://127.0.0.1:8188"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def call(path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def upload(rel):
    """Upload under a name of its own (hash of the path), so that two pictures called jar.png never meet."""
    path = os.path.join(ROOT, rel)
    with open(path, "rb") as f:
        data = f.read()
    name = "o55b-" + hashlib.sha1(rel.encode()).hexdigest()[:8] + "-" + os.path.basename(path)
    mark = "----o55b"
    body = (f'--{mark}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n'
            f'--{mark}\r\nContent-Disposition: form-data; name="image"; filename="{name}"\r\n'
            f'Content-Type: image/png\r\n\r\n').encode() + data + f"\r\n--{mark}--\r\n".encode()
    req = urllib.request.Request(API + "/upload/image", data=body, headers={"Content-Type": f"multipart/form-data; boundary={mark}"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())["name"]


def build(j, seed, name):
    files = [upload(r) for r in j.get("refs", [])]
    k = j["kind"]
    if k == "flux3":
        w, h = j["size"]
        prompt = graphs.layout(j["prompt"], j.get("boxes", []))
        return graphs.flux3(prompt, seed, w, h, name, files, j.get("variant", "bf16"), j.get("upsample", False), j.get("mp", 1.0))
    if k == "qwen":
        return graphs.qwen_edit(j["prompt"], seed, name, files, j.get("lightning", True))
    if k == "seedvr2":
        return graphs.seedvr2(files[0], name, j.get("scale", 2.0), j.get("size", "7b"), seed)
    if k == "lanczos":
        return graphs.lanczos(files[0], name, j.get("scale", 2.0))
    raise ValueError(k)


def main():
    jobs = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    only = sys.argv[3] if len(sys.argv) > 3 else ""
    os.makedirs(out, exist_ok=True)
    bad = 0
    for j in jobs:
        for s in j.get("seeds", [1]):
            n = f"{j['name']}_s{s}"
            p = os.path.join(out, n + ".png")
            if only not in n or os.path.exists(p):
                continue
            try:
                pid = json.loads(call("/prompt", {"prompt": build(j, s, "o55b/" + n)}))["prompt_id"]
            except urllib.error.HTTPError as e:
                bad += 1; print("ERROR", n, e.read().decode(errors="replace")[:1500], flush=True); continue
            while not (h := json.loads(call(f"/history/{pid}")).get(pid)):
                time.sleep(0.5)
            m = {k: v.get("timestamp") for k, v in h["status"].get("messages", [])}
            if h["status"]["status_str"] != "success":
                bad += 1; print("ERROR", n, json.dumps(h["status"])[-1500:], flush=True); continue
            im = h["outputs"]["save"]["images"][0]
            open(p, "wb").write(call("/view?" + urllib.parse.urlencode({k: im[k] for k in ("filename", "subfolder", "type")})))
            t = round((m["execution_success"] - m["execution_start"]) / 1000, 1)
            said = h["outputs"].get("said", {}).get("text")
            print(n, t, flush=True)
            with open(os.path.join(out, "log.jsonl"), "a", encoding="utf-8") as f:
                f.write(json.dumps({"name": n, "seed": s, "seconds": t, **{k: v for k, v in j.items() if k not in ("name", "seeds")},
                                    **({"upsampled": said} if said else {})}, ensure_ascii=False) + "\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
