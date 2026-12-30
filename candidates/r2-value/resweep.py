"""Lovelace-check rewrites on the exact base (lead-b/zero-best), every scope each shared definition can live in."""
import sys, itertools, math
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parent.parent; sys.path.insert(0, str(H/"lab")); import cost, uplc
def r(s, *ps):
    for a, b in ps:
        assert s.count(a) == 1, (s.count(a), a, s); s = s.replace(a, b)
    return s
F0 = "(\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1 = "(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
FIND = "(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z ZCHK) (case t [s s])] (case c [f1 h] v)))])"
EQ = "[#equalsData CH CZ]"
ZC = {"unit": "(case (case c "+EQ+" unit) z)", "twice": "(case c (case "+EQ+" z) z)"}
OWN = "(case ins [find f0 [f0 purpose] false])"
# lovelace forms: shared definitions, the eager part bound before the check, the test inside the payout key
V1 = "[#unValueData [f1 "+OWN+"]]"; O1 = "[#unValueData [f1 o]]"; LE = "#lessThanEqualsInteger"
STRIP = "[#unValueData [#mapData [#mkCons [#headList [#unMapData [f1 "+OWN+"]]] [#mkNilPairData unit]]]]"
SER = "[#serialiseData [#sndPair [#headList [#unMapData [f1 "
FORMS = {
 "ada": ({"ada": "[#lookupCoin $ $]"}, "q ["+LE+" [ada "+V1+"]]", "[q [ada "+O1+"]]"),
 "lov": ({"lov": "(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"}, "q ["+LE+" [lov "+OWN+"]]", "[q [lov o]]"),
 "lov-own": ({"lov": "(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"}, "q "+OWN, "["+LE+" [lov q] [lov o]]"),
 "ada-int": ({"ada": "[#lookupCoin $ $]"}, "q [ada "+V1+"]", "["+LE+" q [ada "+O1+"]]"),
 "val": ({"val": "(\\ o [#unValueData [f1 o]])", "ada": "[#lookupCoin $ $]"}, "q ["+LE+" [ada [val "+OWN+"]]]", "[q [ada [val o]]]"),
 "strip": ({}, "q "+STRIP, "[#valueContains "+O1+" q]"),
 "union-scale": ({}, "q [#unionValue [#scaleValue -1 "+V1+"]]", "["+LE+" zero [#lookupCoin $ $ [q "+O1+"]]]"),
 "union-scale-flip": ({}, "q "+V1, "["+LE+" zero [#lookupCoin $ $ [#unionValue "+O1+" [#scaleValue -1 q]]]]"),
 "serialise": ({"ser": "(\\ o "+SER+"o]]]]])"}, "q [#lessThanEqualsByteString [ser "+OWN+"]]", "[q [ser o]]"),
 "le-under": ({"cmp": "(\\ o ["+LE+" [#lookupCoin $ $ [#unValueData [f1 o]]]])"}, "q "+OWN, "[cmp q [#lookupCoin $ $ "+O1+"]]"),
}
uplc.ARITY["serialiseData"] = 1; uplc.ARITY["lessThanEqualsByteString"] = 2
def build(form, slots, ff, zc, places, qfirst):
    """places: name -> scope 0..5, ff: 0 none, 1 in the one-lock check, 2 in the refund time"""
    d, q, test = FORMS[form]; lets = {i: [] for i in range(6)}
    for n, i in places.items(): lets[i].append(n+" "+({**d, "ff": "(\\ x [f0 [f0 x]])"}[n]))
    L = lambda i: " ".join(lets[i]); W = lambda i, b: "(let ("+L(i)+") "+b+")" if lets[i] else b
    z = ZC[zc].replace("CH", "[ff [f1 h]]" if ff & 1 else "[f0 [f0 [f1 h]]]").replace("CZ", "[ff z]" if ff & 1 else "[f0 [f0 z]]")
    rg = "[ff [f0 range]]" if ff & 2 else "[f0 [f0 [f0 range]]]"
    bind = ["datum [f0 [f1 purpose]]", q]; bind = bind[::-1] if qfirst else bind
    body = ("(case [#equalsData [f0 (case (case tag (case ins (\\ _ #tailList)) ["+LE+" [#unIData "+rg+"] [#unIData [f1 datum]]]) (case fields [find (\\ o (case "+test+" red [f0 o]))] purpose))] "
            "[#constrData zero [#mkCons (case signers [find (\\ x x) [f0 datum] true]) nil]]] unit)")
    body = "(let ("+" ".join(bind)+") "+body+")"
    body = "(case [#unConstrData tx] (\\ zero ins "+W(4, "(case [#dropList 7 ins] (\\ range signers "+W(5, body)+"))")+"))"
    body = "(case [#unConstrData red] (\\ tag fields "+W(3, body)+"))"
    body = "(case more (\\ purpose nil "+W(2, body)+"))"
    body = "(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more "+W(1, body)+"))))"
    pre = lets[0]; early = [p for p in pre if p.startswith("ff")] if ff & 1 else []; late = [p for p in pre if p not in early]
    return "(\\ ctx (let (f0 "+F0+" f1 "+F1+" "+" ".join(early)+" find "+FIND.replace("ZCHK", z)+" "+" ".join(late)+") "+body+"))"
if __name__ == "__main__":
    out = []; tried = 0
    for form, ff, zc, qf in itertools.product(FORMS, (0, 1, 2, 3), ZC, (0, 1)):
        names = list(FORMS[form][0]) + (["ff"] if ff else []); by = {}
        for pl in itertools.product(range(6), repeat=len(names)):
            places = dict(zip(names, pl))
            if ff & 1 and places["ff"]: continue
            s = build(form, None, ff, zc, places, qf); t = uplc.parse(s); tried += 1; b = uplc.bits(t)
            if not by or b < by[0]: by = (b, s, t, places)
        try: c = cost.score(by[2])
        except NotImplementedError as e: out.append((10**6, form, ff, zc, qf, uplc.size(by[2]), by[0], 0, "no cost for %s" % e, by[1])); continue
        out.append((c["award"], form, ff, zc, qf, c["bytes"], c["bits"], round(c["steps"], 1), by[3], by[1]))
    out.sort(key=lambda x: x[0]); print(tried, "programs"); (H/"resweep-best.src").write_text(out[0][-1])
    for o in out[:12]: print(*o[:-1])
    print("best of each form")
    for f in FORMS:
        b = [o for o in out if o[1] == f][0]; print("  ", *b[:-1]); (H/("x-"+f+".src")).write_text(b[-1])
