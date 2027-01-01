"""Draw a job list with the running ComfyUI (the same script as in ch01-opening). Uses the graphs in Opus5.6's local-models folder and changes nothing there.
Usage: python draw.py jobs.py-or-json OUTDIR [name filter]
Job: {"name", "model": flux3|krea2-edit|klein4b|krea2|zimage, "prompt", "size", "seeds", "refs": [names in refs/ or out/ paths]}
Writes log.jsonl with the seconds ComfyUI itself spent on each picture. Existing files are skipped."""
import json, os, runpy, sys, time, urllib.error, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "Opus5.6", "comic", "art", "local-models"))
sys.dont_write_bytecode = True
import draw_jobs as D
from run_trial import call

def find(ref):
    for p in (os.path.join(HERE, "refs", ref + ".png"), os.path.join(HERE, ref)):
        if os.path.exists(p): return p
    raise ValueError("no reference " + ref)

def load(path):
    return runpy.run_path(path)["JOBS"] if path.endswith(".py") else json.load(open(path, encoding="utf-8"))

def main():
    out = os.path.join(HERE, sys.argv[2]); os.makedirs(out, exist_ok=True)
    only = sys.argv[3] if len(sys.argv) > 3 else ""
    todo, bad = [], 0
    for j in sorted(load(sys.argv[1]), key=lambda j: j["model"]):
        for s in j["seeds"]:
            n = f"{j['name']}_{j['model']}_s{s}"; p = os.path.join(out, n + ".png")
            if only in n and not os.path.exists(p):
                try:
                    g = D.graph({**j, "refs": [os.path.abspath(find(r)) for r in j.get("refs", [])]}, s, n)
                    if "mp" in j and "refs" in g: g["refs"]["inputs"]["resolution.megapixels"] = j["mp"]
                    todo.append((n, p, j, s, json.loads(call("/prompt", {"prompt": g}))["prompt_id"]))
                except urllib.error.HTTPError as e:
                    bad += 1; print("ERROR", n, e.read().decode(errors="replace")[:900], flush=True)
    for n, p, j, s, pid in todo:
        while not (h := json.loads(call(f"/history/{pid}")).get(pid)): time.sleep(0.5)
        m = {k: v.get("timestamp") for k, v in h["status"].get("messages", [])}
        if h["status"]["status_str"] != "success":
            bad += 1; print("ERROR", n, json.dumps(h["status"])[-900:], flush=True); continue
        im = h["outputs"]["save"]["images"][0]
        open(p, "wb").write(call("/view?" + urllib.parse.urlencode({k: im[k] for k in ("filename", "subfolder", "type")})))
        t = round((m["execution_success"] - m["execution_start"]) / 1000, 1)
        print(n, t, flush=True)
        with open(os.path.join(HERE, "log.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"name": n, "model": j["model"], "seed": s, "seconds": t, "refs": j.get("refs", []), "prompt": j["prompt"]}) + "\n")
    sys.exit(1 if bad else 0)
main()
