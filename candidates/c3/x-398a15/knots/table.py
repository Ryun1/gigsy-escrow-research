#!/usr/bin/env python3
"""table.py [secs a run] [total secs]: for each convention the smallest term, then everything cheaper or as cheap at one hit in round 1
(w1) and at one miss, then the hit (w2). Resumable: results in out/modes.json"""
import subprocess, re, json, os, sys, time
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here); os.makedirs("out", exist_ok=True)
from modes import modes
S = sys.argv[1] if len(sys.argv) > 1 else "20"; T = float(sys.argv[2]) if len(sys.argv) > 2 else 500; t0 = time.time()
J = "out/modes.json"; R = json.load(open(J)) if os.path.exists(J) else {}
def run(f, b, *a):
    o = subprocess.run(["./enum/knots", f, str(b), f"secs={S}", "show=30", "classes=60", *a], capture_output=True, text=True).stdout
    done = "  complete" in o.split("\n")[0]; res = []; cl = None
    for l in o.split("\n"):
        if l.startswith("== "): cl = l[3:]
        m = re.match(r"  (\d+) bits, steps \[(.*?)\]  (.*)", l)
        if m: res.append((int(m[1]), [int(x) for x in m[2].split(",")], cl, m[3]))
    return done, res, o.split("\n")[0]
for m in modes:
    for pol in ("",):   # "neg" (the test says false for a hit) gave the mirror image in all 11 modes tried: both answers go on, so the branches just swap
        k = (m or "none") + pol
        if k in R and R[k].get("done") and all(R[k].get("info", {1: 1}).values()): continue
        if time.time() - t0 > T: sys.exit(print("time is up, run again"))
        f = f"p/m-{m or 'none'}.txt"; ng = ["neg=1"] if pol else []; full = True; r = []
        for b in range(85, 200, 4):
            d, r, h = run(f, b, *ng); full &= d
            if r: break
            if not d: break
        if not r: R[k] = dict(done=True, complete=False, stopped=b, front=[]); json.dump(R, open(J, "w")); print(k, "nothing up to", b, "complete" if d else "STOPPED", flush=True); continue
        b0 = min(x[0] for x in r); front = list(r); info = {}
        for name, w in (("w1", 0), ("w2", 1)):
            pr = min(5.5 * x[0] + 6.92 * x[1][w] for x in front) + 0.1
            txt = open(f).read(); txt = txt.replace("40 1 keys:hm", f"40 {1 - w} keys:hm").replace("60 0 keys:mhm", f"60 {w} keys:mhm")
            if w: L = txt.split("\n"); i = next(i for i, l in enumerate(L) if l.startswith("probe")); L[i], L[i + 1] = L[i + 1], L[i]; txt = "\n".join(L)   # the miss first: its steps then prune at once
            g = f"out/tmp-{os.getpid()}.txt"; open(g, "w").write(txt)
            d, r2, h = run(g, 400, f"price={pr}", *ng); info[name] = d; front += [(x[0], [x[1][1], x[1][0], *x[1][2:]], *x[2:]) for x in r2] if w else r2; os.unlink(g)
        seen = []; 
        for x in front:
            if x[3] not in [y[3] for y in seen]: seen.append(x)
        R[k] = dict(done=True, complete=full, min=b0, info=info, front=seen); json.dump(R, open(J, "w"))
        f1 = min(seen, key=lambda x: 5.5 * x[0] + 6.92 * x[1][0]); f2 = min(seen, key=lambda x: 5.5 * x[0] + 6.92 * x[1][1])
        print(f"{k:8} min {b0} ({'all' if full else 'STOPPED'})  w1 {5.5*f1[0]+6.92*f1[1][0]:.1f} {f1[0]}b {f1[1][0]}s {info['w1']}  w2 {5.5*f2[0]+6.92*f2[1][1]:.1f} {f2[0]}b {f2[1][1]}s {info['w2']}  {f1[2]}  {f1[3]}", flush=True)
