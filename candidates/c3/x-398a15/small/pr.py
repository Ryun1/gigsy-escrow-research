"""pr.py NAME FILE.src..: bits, price before rounding, wrong answers on all the judge's transactions, with arrays and a few byte builtins added to our engine (in this process only).
Writes FILE.hex beside each. Costs of the array builtins are the judge's own list, W[299..312]."""
import sys, json
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab")]
import engine, uplc
from engine import W, BI, MEM, Bad, is_, lst, pay, bsz, uncbor, C_
class A(tuple): pass
def l2a(l): lst(l); pay(W[307] + W[308] * len(l), W[309] + W[310] * len(l)); return A(l)
def aidx(a, i):
    if a.__class__ is not A or i.__class__ is not int: raise Bad
    pay(W[311], W[312])
    if not 0 <= i < len(a): raise Bad
    return a[i]
def alen(a):
    if a.__class__ is not A: raise Bad
    pay(W[305], W[306]); return len(a)
NEW = dict(listToArray=(90, 1, 1, l2a), indexArray=(91, 1, 2, aidx), lengthOfArray=(89, 1, 1, alen))
for n, (t, f, a, g) in NEW.items(): engine.TAGS[t] = n; uplc.FORCES[n] = engine.FORCES[n] = f; uplc.ARITY[n] = engine.ARITY[n] = a; BI[n] = g
for n, a in dict(sliceByteString=3, appendByteString=2, chooseData=6, lengthOfByteString=1, indexByteString=2, consByteString=2, mkPairData=2, equalsString=2, decodeUtf8=1).items(): uplc.ARITY.setdefault(n, a); engine.ARITY.setdefault(n, a)
import tohex
def bits(src): return uplc.bits(uplc.parse(src), 24)
if __name__ == "__main__":
    d = json.loads((R / f"lab/c3/work/{sys.argv[1]}.json").read_text()); rows = [([uncbor(bytes.fromhex(c)) for c in r["runs"]], bool(r["want"]), r["scored"]) for r in d["rows"]]
    for f in sys.argv[2:]:
        src = Path(f).read_text(); t = uplc.parse(src); h = tohex.tohex(src); Path(f).with_suffix(".hex").write_text(h + "\n"); p = engine.Program(Path(f).with_suffix(".hex")); bad = 0; cs = []
        for cx, want, sc in rows:
            c = [engine.run(p.f, x) for x in cx]; ok = all(x is not None for x in c) if cx else want
            bad += ok != want
            if sc and ok: cs.append(sum(x // MEM for x in c) * .0577 + sum(x % MEM for x in c) * .0000721)
        n = len(h) // 2; run = sum(cs) / max(1, len(cs)); print(f"{Path(f).name}: {44 * n + run:.3f} = {n} bytes ({bits(src)} bits) + {run:.2f} run, {bad} wrong of {len(rows)}")
