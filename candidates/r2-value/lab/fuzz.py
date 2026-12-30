"""lab/fuzz.py CANDIDATE [N] [SEED]: differential test against the real contract's own bytecode.

Per-transaction agreement: a transaction goes through when EVERY lock run passes. Each run is also
compared alone when the transaction spends one lock. Contexts are ledger-shaped (V3)."""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import uplc, cost
from ctx import *
def ok(t, c):
    try: r = uplc.evaluate(t, c)[0]
    except uplc.Fail: return False
    return r == ("unit", ())
def gen(R):
    locks = R.choices([1, 2, 3, 0], [70, 22, 5, 3])[0]
    who = ["poster", "poster*", "builder", "builder*", "thief", "thief*", "contract", "staked", "other"]
    dt = lambda: R.choice([datum(), datum(), datum(), datum(), datum("builder"), C(0, h28(1)), C(0, h28(1), I(DEADLINE), I(1)), C(1, h28(1), I(DEADLINE)), None, I(3), C(0, I(1), I(DEADLINE)), C(0, h28(1), h28(2))])
    amt = lambda: R.choice([100 * ADA, 100 * ADA, 100 * ADA, 100 * ADA - 1, 100 * ADA + 1, 50 * ADA, 200 * ADA, 2 * ADA])
    tok = lambda: R.choice([None, None, None, [(b"\xab" * 28, b"tok", R.randint(1, 9))]])
    ids = R.sample(range(1, 60), 8); ins, own = [], []
    for _ in range(locks):
        r = ref(ids.pop(), R.randint(0, 2)); d = dt(); own.append((r, d))
        ins.append((r, out(R.choice(["contract", "contract", "contract", "staked"]), amt(), d, tok())))
    for _ in range(R.choice([0, 1, 1, 2, 3])):
        ins.append((ref(ids.pop(), R.randint(0, 2)), out(R.choice(["poster", "poster*", "builder", "thief", "other", "other"]), amt(), dt() if R.random() < .3 else None, tok())))
    ins.sort(key=lambda p: (p[0][1][1][0][1], p[0][1][1][1][1]))
    win = R.choice(who)
    outs = [out(R.choice([win, win, R.choice(who)]), amt(), None, tok()) for _ in range(R.choice([0, 1, 1, 2, 3, 4]))]
    signers = R.choice([["poster"], ["poster"], ["poster"], ["builder"], [], ["builder", "thief"], ["builder", "poster"], ["poster", "builder", "thief"]])
    def red():
        x = R.random()
        if x < .55: return AWARD(win)
        if x < .85: return REFUND
        return R.choice([C(2), C(0), C(1, I(0)), C(0, addr(win), I(0)), C(0, addr(win), addr(win)), C(2, addr(win)), C(0, C(1)), C(0, I(5)), C(3), I(0), L(), C(0, C(0, C(0, h28(2)))), C(0, B(b"")), B(b"x"), M(), C(1, addr(win))])
    lo = R.choice([None, DEADLINE, DEADLINE + 1, DEADLINE + 1000, DEADLINE + HOUR, DEADLINE - 1, 0]); hi = R.choice([None, None, DEADLINE + 2 * HOUR])
    one = red(); runs = [context(ins, outs, signers, one if R.random() < .7 else red(), r, d, lo, hi) for r, d in own]
    pol = B(bytes([SCRIPT]) * 28); cred = C(1, h28(SCRIPT))
    if not own or R.random() < .04:   # used as something other than a lock
        runs = [context(ins, outs, signers, red(), None, None, lo, hi, purpose=R.choice([C(0, pol), C(2, cred), C(3, I(0), C(0, cred, C(1))), C(4, C(1, cred)), C(5, I(0), C(0, I(1), cred, C(6))), C(1, ref(61), C(0, datum()))]))]
    return runs
def main(p, n=4000, seed=1):
    t, real = cost.load(p), cost.load(uplc.ROOT / "data/intel/2026-12-27T1358-Ennyw-1193.hex")
    R = random.Random(seed); yes = multi = diff = 0
    for i in range(n):
        runs = gen(R); want = all(ok(real, c) for c in runs); got = all(ok(t, c) for c in runs)
        yes += want; multi += len(runs) > 1
        if want != got:
            diff += 1
            if diff <= 3: print(f"DIFF #{i} seed {seed}: real {want}, candidate {got}, {len(runs)} runs\n  red {[c[1][1][1][1] for c in runs]}")
    print(f"{Path(p).name}: {n} transactions, {yes} allowed, {multi} multi-lock, {diff} differences"); return diff
if __name__ == "__main__": sys.exit(bool(main(sys.argv[1], *map(int, sys.argv[2:]))))
