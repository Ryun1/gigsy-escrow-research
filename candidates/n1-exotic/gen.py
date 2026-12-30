B = open("../gigsy-217.src").read()
def rep(s, *prs):
    for a, b in prs:
        assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    return s
ADA = " ada [#lookupCoin $ $])"; LK = "[f1 (case ins [find f0 [f0 purpose] false])]"
FD = "funded [#lessThanEqualsInteger [ada [#unValueData " + LK + "]]]"; USE = "[funded [ada [#unValueData [f1 o]]]]"
v = {}
v["UNSAFE-contains"] = rep(B, (ADA, ")"), (FD, "lockv [#unValueData " + LK + "]"), (USE, "[#valueContains [#unValueData [f1 o]] lockv]"))
v["union-scale"] = rep(B, (ADA, ")"), (FD, "diff [#unionValue [#scaleValue -1 [#unValueData " + LK + "]]]"), (USE, "[#lessThanEqualsInteger 0 [#lookupCoin $ $ [diff [#unValueData [f1 o]]]]]"))
v["union-scale-lazy"] = rep(B, (ADA, ")"), (FD, "diff [#unionValue [#scaleValue -1 [#unValueData " + LK + "]]]"), (USE, "[(\\ q [#lessThanEqualsInteger 0 q]) [#lookupCoin $ $ [diff [#unValueData [f1 o]]]]]"))
v["insert-contains"] = rep(B, (FD, "put [#insertCoin $ $ [ada [#unValueData " + LK + "]]]"), (USE, "[(\\ v [#valueContains v [put v]]) [#unValueData [f1 o]]]"))
v["insert-contains-e"] = rep(B, (ADA, " e $)"), (FD, "put [#insertCoin e e [#lookupCoin e e [#unValueData " + LK + "]]]"), (USE, "[(\\ v [#valueContains v [put v]]) [#unValueData [f1 o]]]"))
import re
A = re.sub(r"f1 \(\\ x \[#headList .*?\]\) find", "find", B); assert A != B
A = A.replace("f0 (\\ x (case [#unConstrData x] (\\ _ #headList)))", "a (\\ x [#indexArray (case [#unConstrData x] (\\ _ #listToArray))])")
def sub(s):
    # [f0 X] -> [a X 0], [f1 X] -> [a X 1]; bare f0 -> eta
    s = s.replace("find f0 ", "find (\\ y [f0 y]) "); out = []; i = 0; st = []
    while i < len(s):
        if s.startswith("[f0 ", i) or s.startswith("[f1 ", i): st.append(" " + s[i + 2]); out.append("[a "); i += 4; continue
        c = s[i]
        if c == "[": st.append("")
        if c == "]": out.append(st.pop())
        out.append(c); i += 1
    return "".join(out)
v["array-fields"] = sub(A)
# only field 1 through an array; field 0 keeps headList
F1 = "[#headList (case [#unConstrData x] (\\ _ #tailList))]"
v["array-f1"] = rep(B, (F1, "[#indexArray (case [#unConstrData x] (\\ _ #listToArray)) 1]"))
v["drop-f1"] = rep(B, (F1, "[#headList (case [#unConstrData x] (\\ _ [#dropList 1]))]"))
# the transaction as an array
T = rep(B, ("(case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers\n (let (", "(let (t [#indexArray (case [#unConstrData tx] (\\ _ #listToArray))] "),
  ("(case ins [find f0 [f0 purpose] false])", "[find f0 [f0 purpose] false [t 0] t]"),
  ("(case (case tag (case ins (\\ _ #tailList)) [", "(case tag [(case fields [find (\\ o (case " + USE + " datum [f0 o]))]) [t 2] t] (case ["),
  ("[#unIData [f1 datum]]])\n                   (case fields [find (\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))] purpose))", "[#unIData [f1 datum]]] (case fields error purpose)))"),
  ("[f0 range]", "[f0 [t 7]]"), ("(case signers [find (\\ x x) [f0 datum] true])", "[find (\\ x x) [f0 datum] true [t 8] t]"), ("))))))))))))))))", ")))))))))))"+")"))
v["array-tx"] = T
# double-lock check by counting credentials in a Value built over the inputs, on top of the mint field
Z = "[(\\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)) (case t [s s])]"
N = rep(B, (Z, "(case t [s s])"), ("(\\ range signers\n (let (", "(\\ range signers\n (let (lock (case ins [find f0 [f0 purpose] false]) hash (\\ r [#unBData [f0 [f0 [f0 [f1 r]]]]]) "), (LK, "[f1 lock]"))
G = "[#lookupCoin [#unBData [f0 [f0 [f0 lock]]]] $ (case [#unListData [#headList ins]] [(\\ w [w w]) (\\ s h t [#unionValue [#insertCoin [hash h] $ 1 [#unValueData mint]] (case t [s s] [#unValueData mint])])])]"
v["value-count"] = rep(N, ("(\\ range signers\n", "(\\ range signers\n (let (mint [#headList [#dropList 4 ins]])\n"), ("[find (\\ x x) [f0 datum] true])] unit)", "[find (\\ x x) [f0 datum] true])] (case " + G + " unit unit))"), ("))))))))))))))))", ")))))))))))))))))"))
# overwrite variant: no union, count in place
G2 = "(case [#unListData [#headList ins]] [(\\ w [w w]) (\\ s h t [(\\ m [#insertCoin [hash h] $ [#addInteger 1 [#lookupCoin [hash h] $ m]] m]) (case t [s s] [#unValueData mint])])])"
v["value-count2"] = v["value-count"].replace(G, "[#lookupCoin [#unBData [f0 [f0 [f0 lock]]]] $ " + G2 + "]")
for n, s in v.items(): open(n + ".src", "w").write(s)
print(*[n + ".src" for n in v])
v2 = {}
LV = "lockv [#unValueData " + LK + "]"; U = v["UNSAFE-contains"]
v2["ada-head"] = rep(U, (LV, "lockv [#unValueData [#mapData [#mkCons [#headList [#unMapData " + LK + "]] [#mkNilPairData unit]]]]"))
v2["ada-case"] = rep(U, (LV, "lockv [#unValueData [#mapData (case [#unMapData " + LK + "] (\\ e _ [#mkCons e [#mkNilPairData unit]]))]]"))
v2["ada-union"] = rep(U, (LV, "raw " + LK + " lockv [#unValueData raw] tok [#unionValue [#unValueData [#mapData [#tailList [#unMapData raw]]]]]"), ("[#valueContains [#unValueData [f1 o]] lockv]", "[#valueContains [tok [#unValueData [f1 o]]] lockv]"))
G = "g (\\ x [#sndPair [#headList [#unMapData x]]])"
v2["map-twice"] = rep(B, (ADA, " " + G + ")"), (FD, "funded [#lessThanEqualsInteger [#unIData [g [g " + LK + "]]]]"), (USE, "[funded [#unIData [g [g [f1 o]]]]]"))
v2["map-twice2"] = rep(B, (ADA, " " + G + " ada (\\ x [#unIData [g [g [f1 x]]]]))"), (FD, "funded [#lessThanEqualsInteger [ada (case ins [find f0 [f0 purpose] false])]]"), (USE, "[funded [ada o]]"))
for n, s in v2.items(): open(n + ".src", "w").write(s)

X = open("../n1-object/v12-exact-lov-first.src").read()
LOV = " lov (\\ x [#lookupCoin $ $ [#unValueData [f1 x]]])"; OWN = "(case ins [find f0 [f0 purpose] false])"
CUT = lambda own: "locked [#unValueData [#mapData [#mkCons [#headList [#unMapData [f1 " + own + "]]] [#mkNilPairData unit]]]]"
TEST = ("[funded [lov o]]", "[#valueContains [#unValueData [f1 o]] locked]")
v3 = {}
v3["ada-head-exact"] = rep(X, (LOV, ""), ("funded [#lessThanEqualsInteger [lov " + OWN + "]]", CUT(OWN)), TEST)
v3["UNSAFE-contains-exact"] = rep(X, (LOV, ""), ("funded [#lessThanEqualsInteger [lov " + OWN + "]]", "locked [#unValueData [f1 " + OWN + "]]"), TEST)
for n, s in v3.items(): open(n + ".src", "w").write(s)
