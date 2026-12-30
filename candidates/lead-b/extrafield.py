"""extrafield.py CANDIDATE..: awards and refunds whose redeemer carries extra fields, for poster and worker winners. The real contract decides."""
import sys, itertools; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lab"))
import uplc, cost, fuzz
from ctx import *
real = cost.load(uplc.ROOT / "data/intel/2026-12-27T1358-Ennyw-1193.hex"); own, A, d = ref(5), 100 * ADA, datum()
for p in sys.argv[1:]:
    t = cost.load(p); n = bad = opened = 0
    for tag, h, extra, paid, sg, rt in itertools.product((0, 1), (1, 2), ([], [C(0)], [C(1), C(0)]), (A, A - 1, None), (["poster"], []), (0, 1, 2)):
        a = C(0, C(tag, h28(h)), C(1)); outs = [C(0, a, value(paid), C(0), C(1))] if paid else []
        c = context([(own, out("contract", A, d))], outs, sg, C(rt, a, *extra), own, d); x, y = fuzz.ok(t, c), fuzz.ok(real, c)
        n += 1; bad += x != y; opened += x and not y
    print(f"{Path(p).name}: {n} cases, {bad} differences, {opened} wrongly allowed")
