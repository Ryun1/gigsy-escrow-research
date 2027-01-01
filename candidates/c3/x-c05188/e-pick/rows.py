"""rows.py PART OF   every way of writing a part, alone on best-10174 (or with the least it needs), checked on all stored transactions by check.sh's own binary. rows.py 0 2 and 1 2 split the work."""
import sys, subprocess
from price import *; import parts
sys.path.insert(0, str(R / "lab/c3")); import cases
C = scored("escrow"); D = H / "rows"; D.mkdir(exist_ok=True); b0 = price(parts.build(parts.BASE), C); i, n = map(int, sys.argv[1:3])
T = dict(map="m", one="pick", winner="o"); DR = dict(opener="drop", info="straight", ours="more"); B2 = dict(T, frame="two-a"); PK = dict(T, frame="pick")
NEED = {"frame=" + f: T for f in ("pick", "swap", "two-a", "two-b", "open")} | {"frame=both": dict(T, refund="whole", cred="drop", rtag="case"), "frame=ift-constr": dict(map="m"), "frame=ift-unit": dict(map="m"), "frame=null": dict(T, refund="whole"), "frame=flag": dict(T, refund="whole", cred="drop")} \
  | {f"map={m}": B2 for m in ("early", "made", "split", "tail")} | {f"map={m}": PK for m in ("m", "tailcase", "pk")} | {"map=list-pair": {}, "one=pick": B2, "one=testcase": dict(B2, winner="first")} \
  | {f"refund={x}": B2 for x in ("swapped", "flip", "whole", "record", "hands", "hands-lit")} | {"refund=eaten": PK} | {f"rtag={x}": dict(T, frame="both", refund="whole", cred="drop") for x in ("case", "mk")} | {"rtag=dd": dict(T, frame="both", refund="whole", cred="drop", datum="list")} \
  | {f"winner={x}": B2 for x in ("pair", "drop", "snd", "fs")} | {"opener=drop": dict(info="head"), "info=straight": DR, "ours=more": DR, "ours=key": dict(DR, map="list-pair"), "ours=key-case": dict(DR, map="list-pair"), "ours=whole": dict(DR, map="list-pair"), "cred=hit": dict(opener="drop", info="head"),
     "raw=out": dict(g="values"), "info=second": dict(somev="value"), "loop=bool": dict(value="nest"), "datum=list": B2, "datum=named": B2, "dl=case": B2}
L = [(k, v) for k, vs in parts.SLOTS.items() for v in vs if parts.BASE[k] != v]
for k, v in L[i::n]:
    need = NEED.get(f"{k}={v}", {}); s = parts.build({**parts.BASE, **need, k: v}); p = s and price(s, C)
    if not p: print(f"| {k} | {v} | {need} | {'excluded' if not s else 'FAILS'} |"); continue
    f = D / f"{k}-{v}.src"; f.write_text(s + "\n"); g = D / f"x{i}.tok"; g.write_text(cases.tok(uplc.parse(s)) + "\n")
    r = subprocess.run([R / "candidates/c3/tools-b87ff1/bin/size", R / "lab/c3/work/escrow.cases", g, "--check"], capture_output=True, text=True).stdout.strip().splitlines()
    print(f"| {k} | {v} | {', '.join(f'{a}={b}' for a, b in need.items())} | {p[0]-b0[0]:+d} | {p[1]-b0[1]:+.3f} | {5.5*(p[0]-b0[0])+p[1]-b0[1]:+.1f} | {p[2]:.2f} | {r[-1].split('|')[1].strip() if r and '|' in r[-1] else r} |", flush=True)
