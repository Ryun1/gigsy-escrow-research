"""samekey.py CANDIDATE..: awards to a script address whose hash bytes equal the poster's key hash. The real contract pays these."""
import sys, itertools; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lab"))
import uplc, cost, fuzz
from ctx import *
real = cost.load(uplc.ROOT / "data/intel/2026-12-27T1358-Ennyw-1193.hex"); own, A, d = ref(5), 100 * ADA, datum()
for p in sys.argv[1:]:
    t = cost.load(p); n = bad = 0
    for tag, h, stake, paid, sg, first in itertools.product((0, 1), (1, 2), (C(1), C(0, C(0, C(0, h28(0x33))))), (A, A - 1, None), (["poster"], ["builder"], []), (True, False)):
        a = C(0, C(tag, h28(h)), stake); outs = [C(0, a, value(paid), C(0), C(1))] if paid else []
        c = context(sorted([(own, out("contract", A, d)), (ref(9 if first else 1), out("poster", A))], key=lambda x: x[0][1][1][0][1]), outs, sg, C(0, a), own, d)
        n += 1; bad += fuzz.ok(t, c) != fuzz.ok(real, c)
    print(f"{Path(p).name}: {n} cases, {bad} differences")
