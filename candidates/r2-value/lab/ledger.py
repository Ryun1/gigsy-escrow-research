"""lab/ledger.py CANDIDATE [N] [SEED]: the fuzzer's transactions with the fields it leaves empty filled in as a real ledger would:
one redeemer per script input (ours and other contracts'), reference inputs, mint, certificates, withdrawals and fees.
Catches a candidate that counts locks through the redeemers map, or leans on an empty field."""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import uplc, cost, fuzz
from ctx import *
def main(p, n=8000, seed=1):
    t, real = cost.load(p), cost.load(uplc.ROOT / "data/intel/2026-12-27T1358-Ennyw-1193.hex")
    R = random.Random(seed); yes = bad = others = 0
    for i in range(n):
        runs = fuzz.gen(R); redeemer = {}
        for r in runs: redeemer[repr(r[1][1][2][1][1][0])] = r[1][1][1]     # own reference -> its redeemer
        inputs = runs[0][1][1][0][1][1][0][1]; reds = []
        for inp in inputs:
            rf, o = inp[1][1]; cred = o[1][1][0][1][1][0]
            if cred[1][0] == 1:                                             # a script input always has a redeemer
                d = o[1][1][2]; dat = C(0, d[1][1][0]) if d[1][0] == 2 else C(1)
                if repr(rf) not in redeemer: others += 1
                reds.append((C(1, rf), redeemer.get(repr(rf), R.choice([C(0), C(1), I(0), AWARD("builder")]))))
        look = [C(0, ref(R.randint(61, 90)), out(R.choice(["contract", "staked", "other", "builder"]), 100 * ADA, datum())) for _ in range(R.choice([0, 0, 1, 2]))]
        mint = R.choice([M(), M((B(b"\xab" * 28), M((B(b"tok"), I(R.choice([5, -5])))))) ])
        certs = R.choice([L(), L(), L(C(0, C(1, h28(0x5d)), C(1)))]); wd = R.choice([M(), M(), M((C(1, h28(0x5d)), I(3)))])
        if mint[1]: reds.append((C(0, B(b"\xab" * 28)), I(0)))
        if wd[1]: reds.append((C(2, C(1, h28(0x5d))), I(0)))
        def dress(c):
            tx, red, pur = c[1][1]; f = list(tx[1][1])
            f[1], f[3], f[4], f[5], f[6], f[9] = L(*look), I(R.randint(155000, 900000)), mint, certs, wd, M(*reds) if reds else f[9]
            return C(0, ("C", (0, f)), red, pur)
        runs = [dress(c) for c in runs]
        w, g = all(fuzz.ok(real, c) for c in runs), all(fuzz.ok(t, c) for c in runs); yes += w
        if w != g:
            bad += 1
            if bad <= 3: print(f"DIFF #{i} seed {seed}: real {w}, candidate {g}, {len(runs)} runs, {len(reds)} redeemers")
    print(f"{Path(p).name}: {n} ledger-shaped transactions, {yes} allowed, {others} other contracts' inputs, {bad} differences"); return bad
if __name__ == "__main__": sys.exit(bool(main(sys.argv[1], *map(int, sys.argv[2:]))))
