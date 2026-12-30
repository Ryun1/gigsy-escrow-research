"""award_budget.py: what an award costs each posted program per signer, input and output searched, against the reference (mem, cpu)."""
import sys; sys.path[:0] = ["lab/r2", "lab"]; sys.setrecursionlimit(200000)
import engine, gen
from tx import *
from gen import DEADLINE
cfg = gen.load_config("round2"); ref = gen.reference(cfg)
PS = [("reference", ref)] + [(f.split("/")[-1], engine.Program(f)) for f in ("candidates/r3-orch/posted-11124.hex", "candidates/r3-orch/snap5.hex")]
W = addr("builder"); good = cfg.datum(h28(1), DEADLINE)
def wide(n): return C(0, B(bytes([1 + n // 250, n % 250]) + b"\x55" * 30), I(n % 20))
def cur(n, names=1): return tuple((bytes([100 + i]) * 28, b"tok%d" % j, 10**9 + i) for i in range(n) for j in range(names))
def award(nin=0, nout=0, nsig=0, toks=(), junk=None, ada=100 * ADA, after=0):
    lock = Lock(wide(900), ada, good, ("award", W), toks=toks)
    ins = [(wide(i), out("poster", 2 * ADA)) for i in range(max(1, nin))] + [(wide(1000 + i), out("poster", 2 * ADA)) for i in range(after)]
    return Tx(cfg, [lock], ins, [junk or out("poster", 2 * ADA)] * nout + [out(W, ada, toks)], [2] * nsig + [1])
def cost(p, t):
    rs = [engine.run(p.f, c) for c in t.runs()]
    return None if None in rs else tuple(map(sum, zip(*(engine.units(r) for r in rs))))
if __name__ == "__main__":
    base = {n: cost(p, award()) for n, p in PS}; print("smallest award", base)
    rows = {"signer": dict(nsig=100), "input before the lock": dict(nin=101), "input after the lock": dict(after=100), "output, small": dict(nout=100),
            "output like the payment, other ADA": dict(nout=100, junk=out(W, 99 * ADA)), "output to a stake address": dict(nout=100, junk=out(C(0, key(2), STAKES["key"]), ADA)),
            "output with a datum": dict(nout=100, junk=out(W, 100 * ADA, datum=C(2, L(*[I(i) for i in range(50)]))))}
    for k, a in rows.items(): print(f"per {k:36}", {n: tuple(round((x - y) / 100) for x, y in zip(cost(p, award(**a)), base[n])) for n, p in PS})
    for nt in (5, 20, 60, 120):
        tk = cur(nt); print(f"payment of {nt} tokens, alone", {n: cost(p, award(toks=tk)) for n, p in PS})
        b = {n: cost(p, award(toks=tk)) for n, p in PS}
        print("   per other output with the same tokens, 1 ADA less", {n: tuple(round((x - y) / 10) for x, y in zip(cost(p, award(toks=tk, nout=10, junk=out(W, 99 * ADA, tk))), b[n])) for n, p in PS})
    # The largest awards 16,384 bytes could hold, counting only the bytes named and no overhead, so each is larger than a real transaction can be.
    print(f"limits: mem {engine.MAX_MEM}, cpu {engine.MAX_CPU}"); worst = {}
    def show(name, t):
        cs = {n: cost(p, t) for n, p in PS}; print(f"{name:58}", {n: f"{c[0] / engine.MAX_MEM:.1%} mem {c[1] / engine.MAX_CPU:.1%} cpu" for n, c in cs.items()}, [p.answer(t.runs()) for _, p in PS])
        assert all(c[0] <= cs["reference"][0] and c[1] <= cs["reference"][1] for c in cs.values()), "ours costs more"
    show("442 inputs of 37 bytes, the lock last", award(nin=442))
    show("546 signers of 30 bytes, witnesses not counted", award(nsig=546))
    show("420 outputs of 39 bytes before the payment", award(nout=420))
    show("200 inputs, 200 outputs, 40 signers", award(nin=200, nout=200, nsig=40))
    def pay(P): return tuple((bytes([100]) * 28, bytes([i // 250, i % 250]), 1) for i in range(P // 4))      # one policy, 4 bytes a token
    def fill(P):                                          # other outputs, each a datum of small integers (1 byte, the most size per byte) as large as the payment
        n = max(1, (16384 - P) // max(1, P // 2 + 39)); return award(toks=pay(P), nout=n, junk=out(W, 99 * ADA, datum=C(2, L(*[I(1)] * (P // 2 + 20)))))
    for P in (200, 500, 1000, 1500, 2500, 5000): show(f"payment value {P} bytes, the rest datums of integers", fill(P))
    for P in (1000, 2500, 5000): show(f"payment value {P} bytes, other outputs the same but 1 ADA", award(toks=pay(P), nout=max(1, 16384 // P - 1), junk=out(W, 99 * ADA, pay(P))))
