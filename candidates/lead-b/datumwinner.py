"""datumwinner.py CANDIDATE..: awards naming the lock's own datum (or a piece of it) as winner, unpaid or underpaid, over many datum shapes."""
import sys, itertools; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lab"))
import uplc, cost, fuzz
from ctx import *
real = cost.load(uplc.ROOT / "data/intel/2026-12-27T1358-Ennyw-1193.hex"); own, A, k = ref(5), 100 * ADA, h28(1); D_ = I(DEADLINE)
firsts = [k, h28(2), C(0, k), C(1, k), C(0, C(0, k)), C(0, h28(2)), C(1, h28(2)), L(k), I(1), B(b"")]
rests = [(), (D_,), (C(1),), (D_, I(1)), (k,), (addr("builder"),)]
datums = [C(t, f, *r) for t in (0, 1, 2) for f in firsts for r in rests] + [addr("builder"), addr("poster"), addr("contract"), addr("staked")]
pays = [[], [out("builder", 5 * ADA)], [out("builder", A - 1), out("poster", A)], [out("contract", 5 * ADA)], [out("builder", A)]]
for p in sys.argv[1:]:
    t = cost.load(p); n = yes = bad = 0
    for d, o, sg, tag, wrap in itertools.product(datums, pays, (["poster"], ["poster", "builder"]), (0, 1), (0, 1, 2)):
        w = [d, d[1][1][0], C(0, d)][wrap]
        c = context([(own, out("contract", A, d)), (ref(9), out("poster", A))], o, sg, C(tag, w), own, d, DEADLINE + 1)
        r, g = fuzz.ok(real, c), fuzz.ok(t, c); n += 1; yes += r; bad += r != g
        if g and not r and bad < 3: print("THEFT", d, wrap)
    print(f"{Path(p).name}: {n} datum-as-winner cases, {yes} allowed, {bad} differences")
