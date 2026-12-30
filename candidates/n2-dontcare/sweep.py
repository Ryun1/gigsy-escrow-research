"""sweep.py: every contract any session wrote, priced under 13,135: is its failure only on contexts the ledger cannot make?"""
from valid import *
import cost, uplc
S, _ = suite(1500, 21); n = 0; seen = set(); res = []
for p in sorted((ROOT / "candidates").rglob("*.src")):
    if "n2-" in str(p): continue
    try: t = cost.load(str(p)); m = core.named(t); f = core.comp(m); k = core.key(m)
    except Exception: continue
    if k in seen: continue
    seen.add(k)
    try: b = core.bitsof(m); a = core.award(b, core.runtime(f))
    except Exception: continue
    if a >= 13135: continue
    n += 1; d = 0
    for r, w in S:
        d += core.allowed(f, r) != w
        if d > 12: break
    res.append((d, round(a), b, str(p.relative_to(ROOT))))
print("distinct files under 13,135:", n)
for x in sorted(res)[:45]: print(*x)
