"""Same exhaustive search for the refund-time test and the same-credential test of the one-lock check."""
import sys; sys.argv = ["x", "20"]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): from exactenum import *
import lovenum
I = lambda n: ("I", n)
def go(title, vs, oks, budget, secs=100):
    M = len(oks)
    def hit(ty, val, why):
        cls = lambda v: ("F" if v is FAIL else v if ty == "b" or (ty == "I" and -1 < v < 3) else bool(v) if ty in ("LD", "LP") else "?")
        g = {cls(v) for v, k in zip(val, oks) if k}; b = {cls(v) for v, k in zip(val, oks) if not k}
        return len(g) == 1 and not g & b and "F" not in g and "?" not in g
    f, c, n, full = search(vs, budget, secs=secs, U=U2, N=M, WANT=None, hit=hit, cap=1500000); print(title, "all" if full else "PARTLY", "up to", c, "bits,", n, "classes:", dict(sorted(f.items())[:4]) or "none", flush=True)
# time: start strictly after the deadline
T0 = 1800172800000; tc = []
for lo in (None, T0 - 1, T0, T0 + 1, T0 + 10**9, 5, 0):
    for hi in (None, T0 + 10**10):
        for dl in (T0, 3): tc.append((C(0, C(0, C(0) if lo is None else C(1, I(lo)), C(1)), C(0, C(2) if hi is None else C(1, I(hi)), C(0))), C(0, B_(1), I(dl)), lo is not None and lo > dl))
go("time", [("range", "D", tuple(x[0] for x in tc), 12), ("datum", "D", tuple(x[1] for x in tc), 12), ("zero", "I", (0,) * len(tc), 12), ("nil", "LD", ((),) * len(tc), 12)], [x[2] for x in tc], 137)
# one lock: h an earlier input, z the resolved own output
oc = []; val_ = lambda a: dt(val(a))
def outp(k, c, st, a): return C(0, C(0, C(k, B_(c)), C(1) if st is None else C(0, C(0, C(0, B_(st))))), val_(a), C(2, C(0, B_(1), I(5))) if k and c == 1 else C(0), C(1))
for s1, s2 in ((None, None), (3, None), (None, 3), (3, 4), (3, 3)):
    for c in (1, 6):
        for k, d in ((1, c), (0, c), (1, 2), (0, 2)):
            for a in (5, 9): oc.append((C(0, C(0, B_(8), I(0)), outp(k, d, s1, a)), outp(1, c, s2, 5), not (k == 1 and d == c)))
go("one lock", [("h", "D", tuple(x[0] for x in oc), 12), ("z", "D", tuple(x[1] for x in oc), 12), ("zero", "I", (0,) * len(oc), 12), ("nil", "LD", ((),) * len(oc), 12)], [x[2] for x in oc], 123)
