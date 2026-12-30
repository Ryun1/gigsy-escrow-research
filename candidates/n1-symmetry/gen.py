"""Q15 variants: which order P breaks the tie between two locks, and where the credential comparison sits."""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / "r2-onelock")); sys.path.insert(0, str(H.parents[1] / "lab"))
import gen, cost, uplc
from gen import prog, loop, T, REC, FO, E, IN, SG, K, OUTS, EARLY, Q, I, leaf3, F01
V = {}
W = "[(\\ z (case c %s z)) " + REC + "]"
base = lambda chk, **k: prog(loop("k v c", T % (W % chk, FO)), k.pop("IN", IN), SG, **k)
# 1 the record's order: an earlier input with my credential refuses (control)
V["order-earlier"] = base(f"(case {E} z)")
# 2 order by amount: refuse only if the earlier lock holds at most / at least mine -> one-sided by position AND amount: unsafe
LOV = lambda o: f"[#lookupCoin $ $ [#unValueData [f1 {o}]]]"
V["UNSAFE-order-earlier-and-amount"] = base(f"(case {E} z (case [#lessThanEqualsInteger {LOV('[f1 h]')} {LOV('z')}] error z))")
# 3 the check lives only in the refund's dummy operand (own output), award keeps the plain search: award+award unguarded
V["UNSAFE-refund-only"] = prog(loop("k v c", T % (REC, FO)), IN, SG, refund=f"(case ins [(\\ raw _ (case [#unListData raw] (\\ h t (case [#equalsData [f0 h] [f0 purpose]] error purpose)))) ])")
# 4 one 'must differ' function for self-award and one-lock; f0 f0 of [f1 purpose] is the poster, so both sides open the same way
NE = "ne (\\ a b (case [#equalsData [f0 [f0 a]] [f0 [f0 b]]] b))"
def ne():
    s = prog(loop("k v c", T % (f"[(\\ z (case c [ne [f1 h] z] z)) {REC}]", FO)), IN, "SIGN", extra=NE)
    x = f"(case (case tag {OUTS} {EARLY}) (case fields [find {K}] purpose))"
    return s.replace(f"(case [#equalsData [f0 [f0 {x}]] SIGN] unit)", f"(case [#equalsData {SG} [ne {x} [f1 purpose]]] unit)")
V["ne-both-sides"] = ne()
# 5 leader = first input with my credential, found by the same search; quadratic, no unwinding, no flag on the way back
V["leader-first"] = prog(loop("k v c", T % (REC, "(case c h v)")), f"(case ins [find (\\ i [f0 (case ins [find (\\ j [f0 [f0 [f1 j]]]) [f0 [f0 [f1 i]]] false])]) [f0 purpose] false])", SG, ownval="[f1 [f1 %s]]")
# 6 the tie-break is the flag: q is the projection to keep distinct; signers and outputs give an injective one
V["UNSAFE-distinct-by-q"] = prog(loop("k v q", T % (f"[(\\ z (case [#equalsData [q h] [q z]] z)) {REC}]", "h")), f"(case ins [find f0 [f0 purpose] {Q}])", f"(case signers [find {I} [f0 datum] {I}])", award=f"(\\ win rest (case rest win [find {K} win {I}]))", **leaf3)
# 7 poison instead of a flag: equal credentials return v (a reference), which the value reader rejects; the strict funded let traps refunds too
V["UNSAFE-poison-unflagged"] = gen.V["UNSAFE-poison-v"]
# 8 same, signers kept away from the credential reader by the flag
V["poison-flagged"] = base(f"(case {E} z v)")
# 9 the inputs get a loop of their own, so the comparison needs no flag; signers and outputs share a plain one
EACH = "each (\\ f raw _ (case [#unListData raw] [f f]))"
OWNLOOP = f"(case ins [each (\\ s h t (case [#equalsData [f0 h] [f0 purpose]] [(\\ z (case {E} z)) {REC}] [f1 h]))])"
V["own-loop"] = prog(f"(\\ k v c [each (\\ s h t (case [#equalsData [k h] v] {REC} (case c v v)))])", OWNLOOP, SG, extra=EACH)
V["own-loop-field-check"] = prog(f"(\\ k v [each (\\ s h t (case [#equalsData [k h] v] {REC} v))])", OWNLOOP, f"(case signers [find {I} [f0 datum]])", award=f"(\\ win rest (case rest win [find {K} win]))", extra=EACH)
# 10 flag moved into the scrutinee with the projection shared
V["g-scrutinee"] = gen.V["shared-f0f0"]
if __name__ == "__main__":
    for n, s in V.items():
        (H / f"{n}.src").write_text(s + "\n")
        try: r = cost.score(uplc.parse(s)); print(f"{n:34} {r['award']} {r['bytes']}B {r['bits']} {r['steps']:.0f}")
        except uplc.Fail: print(f"{n:34} FAILS a priced award")
