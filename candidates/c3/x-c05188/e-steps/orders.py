"""The ties of d6b from e-left, with steps and lovelace of both paths, and the rows of build.py put on each where their places still exist."""
import build as b, tr, uplc, re
from pathlib import Path
for f in ["../e-pairs/d6b.src"] + sorted(str(p) for p in Path("../e-left").glob("d-*.src")) + ["../../escrow/best-10174.src"]:
    s = Path(f).read_text().strip()
    try: p = b.P.price(s, b.ctx)
    except Exception as e: print(f, repr(e)[:60]); continue
    if not p: continue
    n = []
    for r in b.ctx:
        for c in r:
            try: ex, bu, _ = tr.trace(uplc.parse(s), tr.tup(c))
            except NotImplementedError: continue
            n.append((sum(ex.values()) + 2, round(sum(q for v in bu.values() for _, q in v), 1)))
    print(f"{Path(f).name:26}{p[2]:10.2f} {p[0]} {b.split(s)} steps/builtins {n}")
