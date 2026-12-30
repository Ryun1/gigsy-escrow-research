"""natural.py MAXBITS: only the orders snap5's layout delivers: extra, [entry], rest, [range], then NILs. Also with one of the two checks done elsewhere."""
import sys; sys.argv = ["x", sys.argv[1]]; sys.path.insert(0, "candidates/x15")
import ending as N
from ending import *
M = int(sys.argv[1]); F = []
for b in range(4, M + 1):
    for t in terms(b, 0):
        try: F.append((b, t, comp(t)))
        except engine.Unsupported: pass
print(len(F), "terms up to", M, "bits", flush=True)
def accept(which, c): return (not c["e"] or "e" not in which) and (not c["r"] or "r" not in which)
def test(o, which, late=0):
    cs = sorted([(accept(which, c), c) for _, c in CASES], key=lambda x: -x[0]); hits = []
    for b, t, f in F:
        live = None
        for want, c in cs:
            try: v = go(f, env(c), [c[k] for k in o])
            except (Bad, engine.Over, RecursionError, AttributeError, TypeError, IndexError, KeyError, ValueError, OverflowError): v = None
            ok = {k for k, (_, g) in END.items() if v is not None and g(v)}
            live = (ok if want else set(END) - ok) if live is None else live & (ok if want else set(END) - ok)
            if not live: break
        for k in live or (): hits.append((b, uplc.text(t, tuple(reversed(SCOPE))), " ".join(o), k))
    return sorted(hits)
for which, what in (("er", "both checks"), ("r", "only rest must be empty (extra checked elsewhere, not on the spine)"), ("e", "only extra must be empty (rest checked elsewhere, still delivered)")):
    print("==", what)
    for p in (0, 1):
        for g in (0, 1):
            for n in range(4):
                o = (["e"] if which != "r" else []) + ["p"] * p + ["r"] + ["g"] * g + ["n"] * n
                h = test(o, which); base = 19
                print(f"{' '.join(NAMES[x] for x in o):50} {len(h)} exact", "; least: " + str(h[0][:2]) + " " + h[0][3] if h else "", flush=True)
