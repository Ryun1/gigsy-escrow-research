"""rows.py   every way of writing a part, alone on best-7721 (or with the least it needs), checked on all stored transactions by check.sh's own binary"""
import sys, subprocess, itertools
from price import *; import parts
sys.path.insert(0, str(R / "lab/c3")); import cases
C = scored("counter"); D = H / "rows"; D.mkdir(exist_ok=True); b0 = price(parts.build(parts.BASE), C); n = 0
NEED = {"opener=drop": dict(who="pair+o"), "opener=none": dict(ctx="drop", tx="drop", who="W:pair", elem="drop", option="late"), "tx=late": dict(work="hit", pick="state", place="out"), "elem=rest-open": dict(ilist="head", work="number", pick="end-number"),
        "pick=datum": dict(datum="J"), "pick=n": dict(option="late-J"), "pick=ours": dict(ilist="head"), "pick=info": dict(ilist="head"), "pick=state": dict(work="hit"), "pick=end-number": dict(work="number"), "pick=list": dict(work="list"),
        "work=hit": dict(pick="datum", datum="J"), "work=number": dict(pick="end-number"), "work=list": dict(pick="list"), "V=opened": dict(pick="datum", datum="J"), "place=out": dict(pick="datum", datum="J")}
ONLY = sys.argv[1:]
for k, vs in parts.SLOTS.items():
    if ONLY and k not in ONLY: continue
    for v in vs:
        if parts.BASE[k] == v: continue
        need = NEED.get(f"{k}={v}", {}); c = {**parts.BASE, k: v, **need}; s = parts.build(c); p = s and price(s, C)
        if not p: print(f"| {k} | {v} | NOT BUILT |"); continue
        f = D / f"{k}-{v.replace(':', '')}.src"; f.write_text(s + "\n"); g = D / "x.tok"; g.write_text(cases.tok(uplc.parse(s)) + "\n")
        r = subprocess.run([R / "candidates/c3/tools-b87ff1/bin/size", R / "lab/c3/work/counter.cases", g, "--check"], capture_output=True, text=True).stdout.strip().splitlines()
        print(f"| {k} | {v} | {', '.join(f'{a}={b}' for a, b in need.items())} | {p[0]-b0[0]:+d} | {p[1]-b0[1]:+.3f} | {p[2]:.2f} | {r[-1].split('|')[1].strip() if r and '|' in r[-1] else r} |")
