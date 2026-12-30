"""Lab evaluator against the judge's Scalus: same verdict, mem and cpu on small probes and on the record."""
import sys, json, subprocess
from pathlib import Path
H = Path(__file__).resolve().parent; ROOT = H.parent.parent; sys.path.insert(0, str(ROOT / "lab"))
import uplc, cost, ctx
def cb(n, b): return bytes([b << 5 | n]) if n < 24 else bytes([b << 5 | 24, n]) if n < 256 else bytes([b << 5 | 25]) + n.to_bytes(2, "big") if n < 65536 else bytes([b << 5 | 26]) + n.to_bytes(4, "big") if n < 2**32 else bytes([b << 5 | 27]) + n.to_bytes(8, "big")
def cbor(d):
    if d is None: return b"\0"   # ctx.context leaves a hole here for non-spend purposes
    k, v = d
    if k == "I" and v >= 2**64: b = v.to_bytes((v.bit_length() + 7) // 8, "big"); return b"\xc2" + cb(len(b), 2) + b
    if k == "I": return cb(v, 0) if v >= 0 else cb(-v - 1, 1)
    if k == "B": return cb(len(v), 2) + v
    if k == "L": return cb(len(v), 4) + b"".join(map(cbor, v))
    if k == "M": return cb(len(v), 5) + b"".join(cbor(a) + cbor(b) for a, b in v)
    i, f = v; assert i < 7; return cb(121 + i, 6) + cb(len(f), 4) + b"".join(map(cbor, f))
def run(ts):
    """ts: name -> (term, data arg)"""
    inp = "".join(f"{n} {uplc.encode(t)} {cbor(a).hex()}\n" for n, (t, a) in ts.items()); bad = 0
    out = subprocess.run(["node", str(H / "vm.mjs")], input=inp, capture_output=True, text=True).stdout
    for l in out.splitlines():
        n, ok, m, c, e = json.loads(l); t, a = ts[n]
        try: r = uplc.evaluate(t, a); mine = (r[0] == ("unit", ()), r[1], r[2])
        except uplc.Fail: mine = (False, m, c)
        except NotImplementedError as x: mine = ("missing " + str(x), 0, 0)
        same = mine == (ok, m, c); bad += not same
        if not same or "-v" in sys.argv: print("same" if same else "DIFF", n, "judge", (ok, m, c), "lab", mine, e)
    print(len(ts), "probes,", bad, "differences")
if __name__ == "__main__":
    I, B, C, L, M = ctx.I, ctx.B, ctx.C, ctx.L, ctx.M
    x = C(0, I(1), I(2)); S = lambda e: f"(\\ x (case [(\\ _ unit) {e}] unit))"
    P = {k: (uplc.parse(v), x) for k, v in {
     "unit2": "(\\ x (case unit unit unit))", "int0of3": "(\\ x (case 0 unit true true))", "intneg": "(\\ x (case -1 unit unit))", "intbig": "(\\ x (case 99999999999999999999 unit))",
     "boolT1": "(\\ x (case true unit))", "boolF3": "(\\ x (case false unit unit unit))", "bool0": "(\\ x (case false))", "retbool": "(\\ x true)", "retlam": "(\\ x (\\ y y))",
     "extra-lam": "(\\ x (case [#unConstrData x] (\\ a b c unit)))", "drop": "(\\ x (case (case [#unConstrData x] #dropList) (\\ h t (case t (\\ a b unit) unit))))",
     "nil1": "(\\ x (case (case (case [#unConstrData x] #dropList) (\\ h t (case t (\\ a b b)))) (\\ q r unit)))",
     "nil2": "(\\ x (case (case (case [#unConstrData x] #dropList) (\\ h t (case t (\\ a b b)))) (\\ q r x) unit))",
     "partial": "(\\ x (case [#unConstrData x] (\\ a l [(\\ q unit) (case l [#ifThenElse true])])))", "headless": "(\\ x (case [#unConstrData x] (\\ _ [(\\ q (\\ l unit)) #headList])))",
     "unusedbad": "(\\ x [(\\ q unit) [#equalsData 3]])", "eqtype": "(\\ x (case [#equalsData x 3] unit))", "over": "(\\ x [unit unit])", "letc": "(\\ x (letc (a x b unit) b))",
     "dropneg": "(\\ x (case [#unConstrData x] (\\ _ l (case [#dropList -3 l] (\\ h t unit)))))", "drop9": "(\\ x (case [#unConstrData x] (\\ _ l (case [#dropList 900 l] (\\ h t true) unit))))"}.items()}
    for w, d in {"empty": M(), "ada": ctx.value(5), "tok": ctx.value(100, [(b"\xab" * 28, b"token", 5)]), "zero": M((B(b""), M((B(b""), I(0))))), "neg": M((B(b""), M((B(b""), I(-3))))),
              "emptyinner": M((B(b""), M())), "unsorted": M((B(b"b"), M((B(b""), I(1)))), (B(b"a"), M((B(b""), I(1))))), "dup": M((B(b""), M((B(b""), I(1)))), (B(b""), M((B(b""), I(1)))))}.items():
        P["val-" + w] = (uplc.parse("(\\ x (case [#lessThanEqualsInteger -9 [#lookupCoin $ $ [#unValueData x]]] true unit))"), d)
    for f in ("gigsy-217", "gigsy-221", "record-224"):
        t = cost.load(ROOT / f"candidates/{f}.src")
        for i, c in enumerate(ctx.AWARDS + ctx.REFUNDS): P[f"{f}-{i}"] = (t, c)
    run(P)
    for f in ("gigsy-217", "gigsy-221", "record-224"):
        t = cost.load(ROOT / f"candidates/{f}.src"); print(f, "size lab", uplc.size(t), "aiken", len(uplc.encode(t)) // 2)
