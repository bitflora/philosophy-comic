"""python batch.py jobs.json OUTDIR : same as draw_jobs.py, but queues everything at once"""
import sys, os, json
sys.path.insert(0, os.getcwd())
from concurrent.futures import ThreadPoolExecutor
import draw_jobs as D
from run_trial import render
jobs=json.load(open(sys.argv[1],encoding="utf-8")); out=sys.argv[2]
def one(a):
    j,s=a; n=f"{j['name']}_s{s}"; p=os.path.join(out,n+".png")
    if os.path.exists(p): return n+" exists"
    try: return f"{n} {render(D.graph(j,s,n),p):.0f}"
    except Exception as e: return "ERROR "+n+" "+repr(e)[:600]
todo=[(j,s) for j in jobs for s in j["seeds"]]
with ThreadPoolExecutor(len(todo)) as ex:
    for r in ex.map(one,todo): print(r,flush=True)
