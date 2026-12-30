"""lab/redeem.py CANDIDATE: every redeemer tag and field shape against every timing, signer and payout, compared with the real contract.
Aimed at designs where the refund's time check and the award's payout search share one path."""
import sys, itertools
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import uplc, cost, fuzz
from ctx import *
def main(p):
    t, real = cost.load(p), cost.load(uplc.ROOT / "data/intel/2026-12-27T1358-Ennyw-1193.hex")
    own, A = ref(5), 100 * ADA; n = yes = bad = 0
    for d in (datum(), C(0, h28(1)), C(1, h28(1), I(DEADLINE)), C(0, h28(1), I(DEADLINE), I(1)), datum("builder")):
        pur = C(1, own, C(0, d)); lock = out("contract", A, d)
        for order in (0, 1):
            ins = [(own, lock), (ref(9), out("thief", A))] if order else [(ref(2), out("thief", A)), (own, lock)]
            fs = [addr("builder"), addr("poster"), addr("contract"), pur, own, d, lock, L(lock), L(), M(), I(0), I(1), B(b""), C(0), C(1)]
            fields = [()] + [(f,) for f in fs] + [(addr("builder"), f) for f in fs] + [(f, addr("builder")) for f in fs]
            for tag, f, lo, sg, outs in itertools.product((0, 1, 2, 3, 7), fields, (None, DEADLINE - 1, DEADLINE, DEADLINE + 1), (["poster"], ["builder", "poster"], ["builder"], []),
                    ([], [out("builder", A)], [out("builder", A - 1)], [out("poster", A)])):
                c = context(ins, outs, sg, C(tag, *f), own, d, lo); w, g = fuzz.ok(real, c), fuzz.ok(t, c); n += 1; yes += w
                if w != g:
                    bad += 1
                    if bad <= 5: print("DIFF real", w, "candidate", g, tag, f, lo, sg)
    print(f"{Path(p).name}: {n} redeemer cases, {yes} allowed, {bad} differences"); return bad
if __name__ == "__main__": sys.exit(bool(main(sys.argv[1])))
