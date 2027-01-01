"""two starts for the planted control: A = the live 10,173.78 with the opener written out; B = two-a (10,209.74) with the opener written out, its early check m kept. One joined list of each (drawn) is split; join.py then gets the split programs."""
import sys, random; sys.path.insert(0, "join"); import join as J; from join import *
KEEP = set(); _f = J.fresh
def fresh2(t, m=None):   # as fresh, but a kept name (bound once) isn't renamed
    m = m or {}
    if t[0] == "l" and t[1] in KEEP: return ("l", t[1], J.fresh(t[2], m))
    return _f(t, m)
J.fresh = fresh2
def redk(t, keep):
    t = mapk(t, lambda k: redk(k, keep)) if t[0] not in "vo" else t
    if t[0] == "a" and t[1][0] == "l" and t[1][1] not in keep:
        x, b, a = t[1][1], t[1][2], t[2]; n = occ(x, b); val = a[0] in ("v", "l", "o", "delay")
        if not (n == 0 and not val) and not (a[0] == "l" and n >= 2 and argpos(x, b)): return redk(sub(b, x, a), keep)
    return t
def lets(t):
    if t[0] == "a" and t[1][0] == "l" and t[2][0] != "l": yield t[1][1], t[2]
    for _, k in kids(t): yield from lets(k)
R_ = random.Random(13178)
for n, f in (("A", "join/escrow-live.src"), ("B", "../../x-c05188/e-tag/two-a.src")):
    t = named(uplc.parse("".join(l for l in open(f) if not l.startswith("#")))); keep = {t[1][1]} | {x for x, v in lets(t) if n == "B" and v[0] == "c"}
    KEEP.update(keep); print(n, "names kept", len(keep)); z = redk(t, keep); o = list(splits(z)); Path(f"join/plant/{n}-z.tok").write_text(tok(back(z)) + "\n"); Path(f"join/plant/{n}-split.src").write_text("".join(uplc.show(back(v)) + "\n" if hasattr(uplc, "show") else tok(back(v)) + "\n" for v in o)); Path(f"join/plant/{n}-split.tok").write_text("".join(tok(back(v)) + "\n" for v in o)); print(len(o), "splits")
if "--debug" in sys.argv:
    for x, v in lets(t): print(x, str(v)[:200])
