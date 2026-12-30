"""pairs.py BASE.src maxbits seconds: single replacements that save bits but answer some valid contexts wrongly, then every second replacement that repairs them."""
import faulthandler, signal, mutate as M, sys, time
faulthandler.dump_traceback_later(150, repeat=True)
from mutate import *
maxb = int(sys.argv[2]); tmax = float(sys.argv[3]); SUB = [x for x in S if x[1]][:70] + [x for x in S if not x[1]][:130]; near = []; seen = set(); t0 = time.time()
def muts(root, lim):
    nodes = list(walk(root, (), lambda x: x)); P = {c: v for c, v in pool.items()}
    for t, e, _ in nodes:
        if e is not None: P.setdefault(t, fv(t))
    for t, env, rb in nodes:
        for r, need in ([(None, set())] if env is None else P.items()):
            if env is not None and (r == t or not need <= set(env)): continue
            m = rb(r)
            try: b = core.bitsof(m)
            except Exception: continue
            if b <= lim: yield b, m, core.show(t)[:70] + " => " + ("drop" if env is None else core.show(r)[:70])
for b, m, d in muts(base, B0 - 4):
    k = core.key(m)
    if k in seen: continue
    seen.add(k)
    if time.time() - t0 > tmax * .45: print("phase 1 cut short"); break
    f = core.comp(m); s = 0
    for r, w in SUB:
        try: s += core.allowed(f, r) != w
        except RecursionError: s += 1
        if s >= 25: break
    if 0 < s < 25: near.append((s, b, m, d))
near.sort(key=lambda x: x[0]); print("near misses", len(near), f"{time.time()-t0:.0f}s")
for s, b, m, d in near[:40]: print(s, b - B0, d)
sys.stdout.flush(); U = core.suite(2500, 11); done = 0
for s, b, m, d in near:
    if time.time() - t0 > tmax: break
    done += 1
    t1 = time.time()
    for b2, m2, d2 in muts(m, maxb):
        if time.time() - t0 > tmax: break
        k = core.key(m2)
        if k in seen: continue
        seen.add(k)
        if score(m2) == 0:
            u = sum(core.allowed(core.comp(m2), rr) != w for rr, w in U)
            try: aw = core.award(b2, core.runtime(core.comp(m2)))
            except Exception: aw = -1
            print("PAIR", b2 - B0, f"{aw:.0f}", "shared diffs", u, "|", d, "||", d2); sys.stdout.flush()
            if not u: open(f"pair-{b2}-{int(aw)}.src", "w").write(core.show(m2))
print("first mutants repaired-searched", done, "of", len(near), f"{time.time()-t0:.0f}s")
