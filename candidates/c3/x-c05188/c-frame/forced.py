"""forced.py [the same options as solve.py]: for every way of writing a part, its cost alone and the cheapest whole program that has it (branch and bound on real prices)."""
import io, contextlib, sys
sys.argv += ["room=0", "name=tmp"]
with contextlib.redirect_stdout(io.StringIO()): import solve as S
from solve import *
def best_with(slot, val):
    """cheapest whole program whose choice for this part is val"""
    g = next((g for g, ks in GROUP.items() if slot in ks), slot); top = [1e9, None]
    allow = [x for x, o in enumerate(opts[g]) if o.get(slot, BASE[slot]) == val]
    if not allow: return None
    od = [g] + [k for k in order if k != g]
    tl = [sum(min(0.0, low.get((od[i], od[j]), low.get((od[j], od[i]), 0.0))) for i in range(n, len(od)) for j in range(i + 1, len(od))) for n in range(len(od) + 1)]
    def go(n, got, ch, acc):
        if n == len(od):
            c = dict(BASE)
            for k, x in zip(od, ch): c.update(opts[k][x])
            s = parts.build(c); p = s and price(s, C)
            if p and p[2] < top[0]: top[:] = [p[2], (p[0], p[1], [label(opts[k][x]) for k, x in zip(od, ch) if x], c)]
            return
        k = od[n]
        for x in sorted(allow if n == 0 else range(len(opts[k])), key=lambda x: acc[k][x]):
            v = got + acc[k][x]; new = {}; lo = v
            for m in od[n + 1:]: new[m] = l = [acc[m][y] + W[k, x, m, y] for y in range(len(opts[m]))]; lo += min(l)
            if lo + tl[n + 1] + low0 < top[0] - 1e-6: go(n + 1, v, ch + [x], new)
    go(0, 0.0, [], base1); return top[1] and (top[0], *top[1])
for slot, vals in parts.SLOTS.items():
    for v in vals:
        a = cost({**BASE, slot: v}); r = best_with(slot, v)
        al = f"{a[0]-b0[0]:+4d} {a[1]-b0[1]:+9.3f}" if a else "   not alone    "
        print(f"{slot:9}{v:11}{al} | " + (f"{r[0]:9.3f} {r[1]:4d} {r[2]:9.3f}  {'; '.join(r[3]) or 'as now'}" if r else "none from this start"))
