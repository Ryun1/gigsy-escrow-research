"""run.py FILE.src..: like n1-tools/check.py, for scripts with exotic builtins. Price from the judge's machine, quick differential test in the extended lab model."""
from ext import *
import check, time
from core import Bad, V, D, _need, C_
class Arr(list): pass
def cur(n, f):
    def g(a):
        def h(x):
            b = (*a, x); return f(*b) if len(b) == n else g(b)
        return h
    return g(())
def norm(d): return V({k: q for k, q in d.items() if q})
def ck(v): 
    if v.__class__ is not V: raise Bad
    return v
def ins(c, t, q, v):
    ck(v); _need(c, bytes); _need(t, bytes); _need(q, int)
    if q and max(len(c), len(t)) > 32: raise Bad
    return norm({**v, (c, t): q})
def uni(a, b):
    ck(a); ck(b); return norm({k: a.get(k, 0) + b.get(k, 0) for k in {**a, **b}})
def con(a, b):
    ck(a); ck(b)
    C_[0] += .0577 + (618401 + 1998 * len(a) + 28258 * len(b)) * .0000721
    if any(q < 0 for q in [*a.values(), *b.values()]): raise Bad
    return all(a.get(k, 0) >= q for k, q in b.items())
def idx(a, i):
    if a.__class__ is not Arr or _need(i, int) < 0 or i >= len(a): raise Bad
    return a[i]
core.BI.update(insertCoin=cur(4, ins), unionValue=cur(2, uni), valueContains=cur(2, con), scaleValue=cur(2, lambda n, v: norm({k: _need(n, int) * q for k, q in ck(v).items()})),
  mapData=lambda l: D('M', [(_need(p, core.P).a, p.b) for p in _need(l, list)]), mkNilPairData=lambda u: [] if _need(u, tuple) == () else None,
  listToArray=lambda l: Arr(_need(l, list)), lengthOfArray=lambda a: len(_need(a, Arr)), indexArray=cur(2, idx))
for _n, (_c, _m) in dict(mapData=(68246, 32), mkNilPairData=(7391, 32)).items(): core.FL[_n] = _m * .0577 + _c * .0000721; core.BI[_n] = core.one(_n, core.BI[_n])
if __name__ == "__main__":
    for p in sys.argv[1:]:
        t0 = time.time()
        try: t = uplc.parse(Path(p).read_text())
        except Exception as e: print(p, type(e).__name__, e); continue
        r = real(t)
        if r[0] is None: print(p, "FAILS a priced award", r[1]); continue
        bad = check.quick(t)
        print(f"{p}: award {r[0]} ({r[0]-12856:+d}) {r[1]}B {r[2]} bits ({r[2]-1719:+d}) exec {r[0]-44*r[1]} | quick {len(bad)} diffs of {len(check.S)} [{time.time()-t0:.0f}s]", flush=True)
        for w, g, runs in bad[:3]: print(f"   real {w} cand {g} runs {len(runs)}: {check.brief(runs[0])}"[:330])
