"""pairs.py FILE..: exhaustive small world of 1, 2 and 3 locks (staking, amounts, datum, redeemer, neighbours) against the real contract."""
import sys, itertools
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "candidates/auto")); sys.path.insert(0, str(R / "lab"))
import core, cost
from ctx import *
ST = [C(1), C(0, C(0, C(0, h28(0x33)))), C(0, C(1, I(5), I(6), I(7)))]
lockout = lambda st, a, d: C(0, C(0, C(1, h28(SCRIPT)), st), value(a * ADA), C(2, d), C(1))
def world():
    late = DEADLINE + 1000
    for n in (1, 2, 3):
        amts = [(100,) * n] + ([(100, 50, 200)[:n], (50, 100, 100)[:n]] if n > 1 else [])
        for sts, am, reds in itertools.product(itertools.product(ST[:3 if n < 3 else 2], repeat=n), amts, itertools.product([AWARD("builder"), REFUND], repeat=n)):
            for near in ([], ["poster"], ["other", "other"], ["builder", "other", "other"]):
                for where in (0, 1):                                    # neighbours before/between, or after the locks
                    refs = [10 + 10 * i for i in range(n)]
                    ins = [(ref(r), lockout(s, a, datum())) for r, s, a in zip(refs, sts, am)]
                    ins += [(ref((5 if where == 0 else 45) + 11 * j if where == 0 else 45 + j), out(w, 60 * ADA)) for j, w in enumerate(near)]
                    ins.sort(key=lambda p: p[0][1][1][0][1])
                    for pay in (200, 100, 49):
                        outs = [out("builder", 3 * ADA), out("builder", pay * ADA), out("poster", 9 * ADA)]
                        yield n, [core.mk(context(ins, outs, ["poster"], q, ref(r), datum(), late)) for r, q in zip(refs, reds)]
W = [(n, runs, core.allowed(core.REAL, runs)) for n, runs in world()]
print(len(W), "transactions;", {n: (sum(x[0] == n for x in W), sum(x[0] == n and x[2] for x in W)) for n in (1, 2, 3)}, "(count, allowed by the real contract)")
for p in sys.argv[1:]:
    f = core.comp(core.named(cost.load(p))); bad = {1: 0, 2: 0, 3: 0}; runs2 = [0, 0, 0]
    for n, runs, want in W:
        bad[n] += core.allowed(f, runs) != want
        if n == 2: runs2[sum(core.allowed(f, [r]) for r in runs)] += 1
    print(f"{Path(p).name:40} differences {bad}; two locks, runs accepting 0/1/2: {runs2}")
