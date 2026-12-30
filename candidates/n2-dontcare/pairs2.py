"""pairs2.py BASE maxbits seconds: near-miss first replacement (few wrong answers on valid contexts), then any second one that repairs it within maxbits."""
import sys, time
from mutate import *
maxb = int(sys.argv[2]); tmax = float(sys.argv[3]); SUB = [x for x in S if x[1]][:60] + [x for x in S if not x[1]][:140]; t0 = time.time()
def muts(root, lim, P0):
    nodes = list(walk(root, (), lambda x: x)); P = dict(P0)
    for t, e, _ in nodes:
        if e is not None and t not in P: P[t] = fv(t)
    size = {}
    for t, env, rb in nodes:
        es = set(env) if env is not None else None
        for r, need in ([(None, set())] if env is None else P.items()):
            if env is not None and (r == t or not need <= es): continue
            yield t, r, rb(r)
near = []; seen = set()
for t, r, m in muts(base, 0, pool):
    if time.time() - t0 > tmax * .35: print("phase 1 cut"); break
    try: b = core.bitsof(m)
    except Exception: continue
    if b > B0 + 4: continue
    f = core.comp(m); bad = []
    for x in SUB:
        try: g = core.allowed(f, x[0])
        except RecursionError: g = False
        if g != x[1]:
            bad.append(x)
            if len(bad) > 20: break
    if 0 < len(bad) <= 20: near.append((len(bad), b, m, bad, core.show(t)[:60] + " => " + (core.show(r)[:60] if r else "drop")))
near.sort(key=lambda x: (x[1] > B0 - 1, x[0])); print("near misses", len(near), f"{time.time()-t0:.0f}s"); 
for s, b, m, bad, d in near[:30]: print("  ", s, b - B0, d)
sys.stdout.flush(); done = 0; tried = 0
for s, b, m, bad, d in near:
    if time.time() - t0 > tmax: break
    done += 1
    for t, r, m2 in muts(m, 0, {}):
        if time.time() - t0 > tmax: break
        try: b2 = core.bitsof(m2)
        except Exception: continue
        if b2 > maxb: continue
        tried += 1; f = core.comp(m2)
        try:
            if any(core.allowed(f, x[0]) != x[1] for x in bad[:4] + SUB[:3]): continue
        except RecursionError: continue
        if score(m2) == 0:
            u = marker_diffs = sum(core.allowed(f, rr) != w for rr, w in core.suite(800, 11))
            print("PAIR", b2, round(core.award(b2, core.runtime(f))), "shared diffs", u, "|", d, "||", core.show(t)[:80], "=>", core.show(r)[:80] if r else "drop"); sys.stdout.flush()
print("first mutants searched", done, "of", len(near), "second mutants", tried, f"{time.time()-t0:.0f}s")
