"""rows.py PART OF   every way of writing a part, alone on best-10174 (or with the least it needs), checked on all stored transactions by check.sh's own binary. rows.py 0 2 and 1 2 split the work."""
import sys, subprocess
from price import *; import parts
sys.path.insert(0, str(R / "lab/c3")); import cases
C = scored("escrow"); D = H / "rows"; D.mkdir(exist_ok=True); b0 = price(parts.build(parts.BASE), C); i, n = map(int, sys.argv[1:3])
NEED = {"opener=drop": dict(info="snd"), "raw=out": dict(g="values"), "info=second": dict(somev="value"), "names=FN": {}}
L = [(k, v) for k, vs in parts.SLOTS.items() for v in vs if parts.BASE[k] != v]
for k, v in L[i::n]:
    need = NEED.get(f"{k}={v}", {}); s = parts.build({**parts.BASE, k: v, **need}); p = s and price(s, C)
    if not p: print(f"| {k} | {v} | {need} | {'excluded' if not s else 'FAILS'} |"); continue
    f = D / f"{k}-{v}.src"; f.write_text(s + "\n"); g = D / f"x{i}.tok"; g.write_text(cases.tok(uplc.parse(s)) + "\n")
    r = subprocess.run([R / "candidates/c3/tools-b87ff1/bin/size", R / "lab/c3/work/escrow.cases", g, "--check"], capture_output=True, text=True).stdout.strip().splitlines()
    print(f"| {k} | {v} | {', '.join(f'{a}={b}' for a, b in need.items())} | {p[0]-b0[0]:+d} | {p[1]-b0[1]:+.3f} | {5.5*(p[0]-b0[0])+p[1]-b0[1]:+.1f} | {p[2]:.2f} | {r[-1].split('|')[1].strip() if r and '|' in r[-1] else r} |", flush=True)
