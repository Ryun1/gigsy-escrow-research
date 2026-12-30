"""budget.py: what each program uses as inputs, outputs and signers grow, against the reference (mem, cpu in millions)."""
import sys; sys.path[:0] = ["lab/r2", "lab", "candidates/x-red"]
import engine, family as F
from tx import *
import tx as T
def wide(n): return C(0, B(bytes([1 + n // 250]) + bytes([n % 250]) * 31), I(0))
def cost(p, runs): r = [engine.run(p.f, c) for c in runs]; return "refused" if None in r else (sum(x >> 60 for x in r), round(sum(x & engine.MEM - 1 for x in r) / 1e6))
KEY = F.KEY; good = F.good; toks = tuple((bytes([i]) * 28, b"t%d" % j, 5) for i in range(1, 6) for j in range(4))
def award(n, m, k, tk=()): return Tx(F.cfg, [Lock(wide(400), datum=good, act=("award", KEY), toks=tk)], [(wide(i), out("poster", 100 * ADA)) for i in range(n)], [out("poster", 100 * ADA, tk)] * m + [out(KEY, 100 * ADA, tk)], [2] * k + [1])
def refunds(n, k=0): return Tx(F.cfg, [Lock(wide(i), datum=good, act=("refund",)) for i in range(n)], [], [], [2] * k + [1], lo=DEADLINE + 1)
for name, t in [("award", award(1, 0, 0)), ("100 more inputs", award(101, 0, 0)), ("100 more outputs", award(1, 100, 0)), ("100 more signers", award(1, 0, 100)), ("300 inputs", award(300, 0, 0)), ("250 outputs", award(1, 250, 0)), ("60 outputs of 20 tokens", award(1, 60, 0, toks)), ("400 signers", award(1, 0, 400)),
                ("1 refund", refunds(1)), ("12 refunds, 12 signers", refunds(12, 11)), ("150 refunds", refunds(150)), ("250 refunds", refunds(250)), ("350 refunds", refunds(350))]:
    runs = t.runs(); print(f"{name:26}", "reference", cost(F.ref, runs), F.ref.answer(runs), *[f"| {cost(p, runs)} {p.answer(runs)}" for p in F.PS])
