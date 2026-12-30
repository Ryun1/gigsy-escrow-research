"""Tokens in the lock and in the payouts, every amount around the locked lovelace, against the real contract."""
import sys, itertools
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H/"lab"))
import uplc, cost, fuzz
from ctx import *
real = cost.load(uplc.ROOT/"data/intel/2026-12-27T1358-Ennyw-1193.hex")
P, Q = b"\xab"*28, b"\xcd"*28; A = 100*ADA; own = ref(5)
TOK = [None, [(P, b"t", 5)], [(P, b"", 1)], [(P, b"t", 5), (Q, b"u", 2**70)], [(P, b"t", 6)]]
def main(p):
    t = cost.load(p); n = yes = bad = 0
    for lt, ot, ot2, amt, amt2, red, first, two in itertools.product(TOK, TOK, TOK, (1, A-1, A, A+1, 2**62), (A-1, A), (AWARD("builder"), AWARD("poster"), REFUND), (0, 1), (0, 1)):
        ins = [(own, out("contract", A, datum(), lt)), (ref(9 if first else 1), out("contract" if two else "poster", A, datum(), ot))]
        ins.sort(key=lambda x: x[0][1][1][0][1])
        outs = [out("builder", amt, None, ot), out("poster", A, None, lt), out("builder", amt2, None, ot2)]
        runs = [context(ins, outs, ["poster"], red, o, datum(), DEADLINE+1) for o, x in ins if x[1][1][0] == addr("contract")]
        w, g = all(fuzz.ok(real, c) for c in runs), all(fuzz.ok(t, c) for c in runs); n += 1; yes += w
        if w != g:
            bad += 1
            if bad == 1: print("DIFF real", w, "candidate", g, lt, ot, amt, amt2)
    print(f"{Path(p).name}: {n} token transactions, {yes} allowed, {bad} differences")
for p in sys.argv[1:]: main(p)
