"""Variants of gigsy-217 whose input search returns an object. Writes v*.src; price them with n1-tools/check.py."""
from pathlib import Path
D = Path(__file__).parent; src = (D.parent / "gigsy-217.src").read_text()
def sub(s, *rs):
    for a, b in rs: assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    return s
ADA = "ada [#lookupCoin $ $]"; HIT = "(case c [f1 h] v)"
CHK = "(case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z)"
FUN = "[#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]]"
OUT = "[ada [#unValueData [f1 o]]]"; CALL = "(case ins [find f0 [f0 purpose] false])"
ada_first = sub(src, (" " + ADA, ""), ("find (\\ k", ADA + " find (\\ k"))
KEY = "(\\ o (case [funded %s] datum [f0 o]))" % OUT
V = {}
# one lovelace reader for lock and outputs
V["v1-lov"] = sub(src, (ADA, "lov (\\ x [#lookupCoin $ $ [#unValueData [f1 x]]])"), (FUN, "[#lessThanEqualsInteger [lov %s]]" % CALL), (OUT, "[lov o]"))
V["v2-lov-part"] = sub(src, (ADA, "lov [(\\ a x [a [#unValueData [f1 x]]]) [#lookupCoin $ $]]"), (FUN, "[#lessThanEqualsInteger [lov %s]]" % CALL), (OUT, "[lov o]"))
# Scott pair: [equalsData cred], [lessThanEquals lovelace]
PAIR = "(case c (\\ s [s [#equalsData [f0 [f0 [f1 h]]]] [#lessThanEqualsInteger [ada [#unValueData [f1 [f1 h]]]]]]) v)"
V["v3-pair"] = sub(ada_first, (HIT, PAIR), (CHK, "(case [z (\\ a b a) [f0 [f0 [f1 h]]]] z)"), (FUN, "[%s (\\ a b b)]" % CALL))
# native constr as the object
V["v4-constr"] = sub(ada_first, (HIT, PAIR.replace("(\\ s [s ", "(constr 0 ").replace("]]) v)", "]) v)")),
                     (CHK, "(case z (\\ a b (case [a [f0 [f0 [f1 h]]]] z)))"), (FUN, "(case %s (\\ a b b))" % CALL))
# object = the lock's own field list (caseable)
V["v5-fields"] = sub(src, (HIT, "(case c (case [#unConstrData [f1 h]] (\\ _ x x)) v)"), ("[f0 [f0 z]]", "[f0 [#headList z]]"),
                     (FUN, "[#lessThanEqualsInteger [ada [#unValueData (case %s (\\ _ r [#headList r]))]]]" % CALL))
# object = credential tester with the output alongside, tester applied to an output
V["v6-tester"] = sub(src, (HIT, "(case c (\\ g [g [f1 h]]) v)"), (CHK, "(case [z (\\ o [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 o]]])] z)"),
                     (FUN, "[%s (\\ o [#lessThanEqualsInteger [ada [#unValueData [f1 o]]]])]" % CALL))
# credential reader shared by skip branch, final test and refund clock
V["v7-cred"] = sub(src, ("find (\\ k", "q (\\ x [f0 [f0 x]]) find (\\ k"), (CHK, "(case [#equalsData [q [f1 h]] [q z]] z)"),
                   ("[f0 [f0 [f0 range]]]", "[q [f0 range]]"), ("[f0 [f0 (case (case tag", "[q (case (case tag"), ("[f0 o]))] purpose))]]", "[f0 o]))] purpose))]"))
V["v8-cred-lov"] = sub(V["v7-cred"], (ADA, "lov (\\ x [#lookupCoin $ $ [#unValueData [f1 x]]])"), (FUN, "[#lessThanEqualsInteger [lov %s]]" % CALL), (OUT, "[lov o]"))
# search answers n at the end of the list; hit hands (h t) to a second search of the tail for another lock.
# Third argument n: () for signers, nil for outputs (both not Data: consumer fails), (constr 0 q) for phase 1, own output in phase 2
F = "find (\\ k v n raw _ [(\\ w (case [#unListData raw] [w w] n)) (\\ s h t (case [#equalsData [k h] v] (case t [s s] n) (case n (\\ q [q h t]) v)))])"
i = src.index("find (\\ k"); j = src.index(" ada [#lookup")
P2 = src[:i] + F + src[j:]
V["v9-tail"] = sub(P2, (CALL, "(case ins [find f0 [f0 purpose] (constr 0 (\\ h t [find (\\ x [f0 [f0 [f1 x]]]) [f0 [f0 [f1 h]]] [f1 h] [#listData t] unit]))])"))
V["v10-tail-cred"] = sub(P2, (CALL, "[(\\ g (case ins [find f0 [f0 purpose] (constr 0 (\\ h t [find g [g h] [f1 h] [#listData t] unit]))])) (\\ x [f0 [f0 [f1 x]]])]"))
# UNSAFE: compares whole addresses, so two locks with different staking halves both pass
V["UNSAFE-address"] = sub(src, (CHK, "(case [#equalsData [f0 [f1 h]] [f0 z]] z)"))
for n, s in V.items(): (D / f"{n}.src").write_text(s)
# exact self-award (r2-ledger/exact-red) with the shared lovelace reader, in both let orders
ex = (D.parent / "r2-ledger/exact-red.src").read_text(); LOV = "lov (\\ x [#lookupCoin $ $ [#unValueData [f1 x]]])"
e1 = sub(ex, (ADA, LOV), (FUN, "[#lessThanEqualsInteger [lov %s]]" % CALL), (OUT, "[lov o]"))
W = {"v11-exact-lov": e1, "v12-exact-lov-first": sub(e1, (" " + LOV, ""), ("find (\\ k", LOV + " find (\\ k")), "v13-exact-ada-first": sub(ex, (" " + ADA, ""), ("find (\\ k", ADA + " find (\\ k"))}
# flag replaced by the object itself: c is (constr 0 check result) for inputs, nil / true elsewhere
W["v14-flag-object"] = sub(src, (HIT, "(case c (\\ p q [q h]) v)"), ("(\\ z (case c %s z))" % CHK, "(\\ z (case c (\\ p q [p h z]) z))"),
    ("[f0 purpose] false]", "[f0 purpose] (constr 0 (\\ h z %s) f1)]" % CHK))
for n, s in W.items(): (D / f"{n}.src").write_text(s)
