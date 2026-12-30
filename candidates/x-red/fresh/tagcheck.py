"""tagcheck.py: the one other shape found by hand: an output that is Constr 1, with a script address as the winner. No ledger makes one."""
import sys; sys.path[:0] = ["lab/r2", "lab"]
import engine, gen
from tx import *
cfg = gen.load_config("round2"); ref = gen.reference(cfg); our = engine.Program("candidates/r3-orch/snap5.hex"); A = 100 * ADA; good = C(0, h28(1), I(DEADLINE)); w = addr("other")
for t in (0, 1): r = Tx(cfg, [Lock(5, datum=good, act=("award", w))], [], [C(t, w, value(A), C(0), NONE)]).runs(); print(f"output Constr {t}, script winner: reference {ref.answer(r)} ours {our.answer(r)}")
