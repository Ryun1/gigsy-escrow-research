"""lab/grid.py CANDIDATE: exhaustive differential grid of awkward datums, redeemers, purposes and payouts."""
import sys, itertools
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import uplc, cost, fuzz
from ctx import *
def main(p):
    t, real = cost.load(p), cost.load(uplc.ROOT / "data/intel/2026-12-27T1358-Ennyw-1193.hex")
    A = 100 * ADA; own, other = ref(5), ref(7); k = h28(1)
    datums = [datum(), None, I(3), L(), B(b"x"), M(), C(0), C(0, k), C(0, k, I(DEADLINE), I(1)), C(1, k, I(DEADLINE)), C(5, k, I(DEADLINE)), C(0, I(1), I(DEADLINE)),
              C(0, k, k), C(0, C(0, k), I(DEADLINE)), C(0, I(DEADLINE), k), datum("builder"), C(0, B(b""), I(DEADLINE)), C(0, k, I(-5)), C(0, k, I(2**70))]
    n = yes = bad = 0
    def check(runs, note):
        nonlocal n, yes, bad
        w = all(fuzz.ok(real, c) for c in runs); g = all(fuzz.ok(t, c) for c in runs); n += 1; yes += w
        if w != g:
            bad += 1
            if bad <= 8: print("DIFF real", w, "candidate", g, note)
    for d in datums:
        lock = out("contract", A, d); inp = C(0, own, lock); purpose = C(1, own, C(0, d) if d else C(1))
        fakes = [addr(w) for w in ("builder", "builder*", "poster", "poster*", "contract", "staked", "other")] + [
            d or C(1), purpose, own, C(0, d or I(0)), lock, inp, value(A), value(5 * ADA), C(1), k, I(0), L(), M(), B(b""), C(0, k), C(0, C(0, k)), C(0, L(k)), C(0, C(1, k), C(1)), C(1, C(0, h28(2)), C(1))]
        reds = [C(tag, f, *x) for tag in (0, 1, 2) for f in fakes for x in ([], [I(0)], [L()], [f], [value(A)], [lock])] + [C(tag) for tag in range(4)] + [I(0), I(1), L(), M(), B(b"")]
        for red in reds:
            for outs in ([], [out("builder", A)], [out("builder", A - 1), out("builder", A)], [out("contract", A), out("poster", A), out("staked", A)], [out("builder*", A), out("poster*", A)]):
                for lo in (None, DEADLINE + 1):
                    check([context([(own, lock), (other, out("poster", A))], outs, ["poster"], red, own, d, lo)], (red, d))
    d = datum(); L1 = out("contract", A, d); refs = [ref(i) for i in range(1, 6)]
    # one, two and three locks among up to four inputs, in every position, with a redeemer each
    for size in range(1, 5):
        for kinds in itertools.product(("contract", "staked", "poster", "other"), repeat=size):
            ins = [(refs[i], out(w, A, d)) for i, w in enumerate(kinds)]; own_ = [refs[i] for i, w in enumerate(kinds) if w in ("contract", "staked")]
            if not own_ or len(own_) > 3: continue
            for rs in itertools.product((AWARD("builder"), AWARD("thief"), REFUND), repeat=len(own_)):
                for outs in ([out("builder", A), out("thief", A)], [out("thief", A)]):
                    check([context(ins, outs, ["poster"], r, o, d, DEADLINE + 1) for r, o in zip(rs, own_)], kinds)
    # every signer order, and every other script purpose
    for m in range(4):
        for s in itertools.permutations(("poster", "builder", "thief"), m):
            for red in (AWARD("builder"), AWARD("poster"), REFUND):
                for lo in (None, DEADLINE - 1, DEADLINE, DEADLINE + 1):
                    for own_only in (True, False):
                        check([context([(own, L1)] + ([] if own_only else [(other, out("thief", A))]), [out("builder", A), out("poster", A)], s, red, own, d, lo)], s)
    cred = C(1, h28(SCRIPT))
    for pur in (C(0, h28(SCRIPT)), C(0, own), C(2, cred), C(2, own), C(3, I(0), C(0, cred, C(1))), C(4, C(1, cred)), C(5, I(0), C(0, I(1), cred, C(6))), C(1, ref(40), C(0, d)), C(1, own, C(1))):
        for red in (AWARD("builder"), REFUND):
            check([context([(own, L1)], [out("builder", A)], ["poster"], red, own, d, DEADLINE + 1, purpose=pur)], pur)
    print(f"{Path(p).name}: grid of {n} transactions, {yes} allowed, {bad} differences"); return bad
if __name__ == "__main__": sys.exit(bool(main(sys.argv[1])))
