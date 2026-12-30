"""assumptions.py: contexts NO ledger can produce, one per fact the programs lean on. Shows which program really needs which fact."""
import sys; sys.path[:0] = ["lab/r2", "lab", "candidates/x-red"]
import family as F
from tx import *
from tx import D
import tx as T
KEY, SCR, good, A = F.KEY, F.SCR, F.good, F.A; coin = F.coins[1]
def edit(t, i, fn):
    def e(c): f = list(c.v[1][0].v[1]); f[i] = fn(f[i]); return C(0, D("C", (0, f)), *c.v[1][1:])
    t.edit = e; return t
def tx(act, outs, lo=None): return Tx(F.cfg, [Lock(5, datum=good, act=act)], coin, outs, lo=lo)
o1 = lambda w: C(1, w, value(A), C(0), NONE)
own = lambda: Lock(5, datum=good).output()
only = lambda p, r, lo=None, certs=(): Tx(F.cfg, [], coin, [out(KEY, A)], lo=lo, only=[(p, r)], tail=[(C(1, T.ref(5)), r)])
T_ = [("lower bound not closed, award", edit(tx(("award", KEY), [out(KEY, A)]), 7, lambda r: C(0, C(0, C(0), C(0)), r.v[1][1]))), ("lower bound not closed, script Constr 0 []", edit(tx(("award", KEY), [C(0, KEY, value(A), C(0), C(0))]), 7, lambda r: C(0, C(0, C(0), C(0)), r.v[1][1]))), ("datum Constr 0 [x]", tx(("raw", C(0, KEY, I(0))), [C(0, KEY, value(A), C(0, I(0)), NONE)])),
      ("output Constr 1, script winner", tx(("award", SCR), [o1(SCR)])), ("output Constr 1, redeemer tag 1", tx(("raw", C(1, KEY)), [o1(KEY)])),
      ("empty redeemers map, refund", edit(tx(("refund",), [], DEADLINE + 1), 9, lambda m: M())), ("empty redeemers map, award", edit(tx(("award", KEY), [out(KEY, A)]), 9, lambda m: M())),
      ("own input twice, second paid", edit(tx(("award", KEY), [out(KEY, 7 * ADA)]), 0, lambda l: L(*l.v, C(0, T.ref(5), out("contract", 7 * ADA, datum=C(2, good)))))),
      ("own input twice, both alike, extra redeemer field", edit(tx(("raw", C(0, KEY, I(0))), [out(KEY, A)]), 0, lambda l: L(*l.v, *l.v))),
      ("other purpose with a full datum, refund", only(C(3, I(0), C(0, good)), C(1), DEADLINE + 1)), ("spend purpose with a third field", Tx(F.cfg, [Lock(5, datum=good)], coin, [], lo=DEADLINE + 1, only=[(C(1, T.ref(5), C(0, good), I(0)), C(1))])),
      ("option datum with a second field", Tx(F.cfg, [Lock(5, datum=good)], coin, [], lo=DEADLINE + 1, only=[(C(1, T.ref(5), C(0, good, I(0))), C(1))]))]
print("order:", *F.FILES)
for n, t in T_: r = t.runs(); print(f"{n:52} reference {F.ref.answer(r)} ours", [p.answer(r) for p in F.PS])
