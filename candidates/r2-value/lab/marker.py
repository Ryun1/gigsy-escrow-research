"""lab/marker.py CANDIDATE..: awards whose named 'winner' is some other piece of the transaction (an output, the lock,
the purpose, the range..), with that output paid, underpaid or missing. Must match the real contract."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import uplc, cost, fuzz
from ctx import *
def subterms(d):
    yield d
    k, v = d
    for x in (v[1] if k == "C" else v if k == "L" else [y for p in v for y in p] if k == "M" else []): yield from subterms(x)
def main(p, real):
    t = cost.load(p); n = bad = 0; own, d = ref(5), datum(); A = 100 * ADA
    for outs in ([], [out("thief", 5 * ADA)], [out("builder", A - 1), out("poster", A)], [out("builder", A)], [out("contract", 5 * ADA, d), out("thief", A)]):
        for extra in ([], [I(1)]):
            mk = lambda w: context([(ref(2), out("poster", A)), (own, out("contract", A, d))], outs, ["poster"], C(0, w, *extra), own, d, DEADLINE - HOUR, DEADLINE)
            for w in {repr(s): s for s in subterms(mk(I(0)))}.values():
                n += 1; bad += fuzz.ok(t, mk(w)) != fuzz.ok(real, mk(w))
    print(f"{Path(p).name}: {n} fake winners, {bad} differences"); return bad
if __name__ == "__main__":
    real = cost.load(uplc.ROOT / "data/intel/2026-12-27T1358-Ennyw-1193.hex")
    sys.exit(sum(main(p, real) for p in sys.argv[1:]) > 0)
