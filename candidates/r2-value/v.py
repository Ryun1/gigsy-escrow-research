"""Prices hand rewrites of the value / payout / self-award / refund parts of gigsy-217."""
import subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parent.parent
B = (R/"candidates/gigsy-217.src").read_text()
def r(s, *ps):
    for a, b in ps:
        assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    return s
L = "[ada [#unValueData [f1 "
ADA = "ada [#lookupCoin $ $]"
RET = "(case c [f1 h] v)"
CHK = "[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]]"
OWN = "(case ins [find f0 [f0 purpose] false])"
FUN = "funded [#lessThanEqualsInteger [ada [#unValueData [f1 "+OWN+"]]]]"
PK = "[funded [ada [#unValueData [f1 o]]]]"
END = "[find (\\ o (case "+PK+" datum [f0 o]))] purpose))]]"
T = "[f0 [f0 (case (case tag"
OLDLE = "[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
V = {}
V["lovfn"] = r(B, (ADA, "lov (\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"), ("[ada [#unValueData [f1 "+OWN+"]]]", "[lov "+OWN+"]"), ("[ada [#unValueData [f1 o]]]", "[lov o]"))
V["lov-partial"] = r(B, (ADA, "lov [(\\ a o [a [#unValueData [f1 o]]]) [#lookupCoin $ $]]"), ("[ada [#unValueData [f1 "+OWN+"]]]", "[lov "+OWN+"]"), ("[ada [#unValueData [f1 o]]]", "[lov o]"))
V["empty-shared"] = r(B, (ADA, "ada [(\\ e [#lookupCoin e e]) $]"))
V["unmap"] = r(B, (ADA, "m (\\ x (case [#headList [#unMapData x]] (\\ _ v v)))"), ("[ada [#unValueData [f1 "+OWN+"]]]", "[#unIData [m [m [f1 "+OWN+"]]]]"), ("[ada [#unValueData [f1 o]]]", "[#unIData [m [m [f1 o]]]]"))
V["own-let"] = r(B, (FUN, "own "+OWN), (PK, "[#lessThanEqualsInteger [ada [#unValueData [f1 own]]] [ada [#unValueData [f1 o]]]]"), ("[f0 o]))] purpose))", "[f0 o]))] own))"))
V["marker-red"] = r(B, (" datum [f0 o]", " red [f0 o]"))
V["marker-red-inline-datum"] = r(B, (" datum [f0 o]", " red [f0 o]"), ("datum [f0 [f1 purpose]] ", ""), ("[f1 datum]", "[f1 [f0 [f1 purpose]]]"), ("[f0 datum]", "[f0 [f0 [f1 purpose]]]"))
V["UNSAFE-f0-outside-marker"] = r(B, ("(case "+PK+" datum [f0 o])", "[f0 (case "+PK+" red o)]"))
V["return-h"] = r(B, (RET, "h"), (CHK, "[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 [f1 z]]]]"), ("[f1 (case ins", "[f1 [f1 (case ins"), ("false])]]]]", "false])]]]]]"), (T, "[f0 [f0 [f0 (case (case tag"), ("purpose))]]", "range))]]]"))
V["ff"] = r(B, (ADA, "ff (\\ x [f0 [f0 x]]) "+ADA), (CHK, "[#equalsData [ff [f1 h]] [ff z]]"), ("[f0 [f0 [f0 range]]]", "[ff [f0 range]]"), (T, "[ff (case (case tag"), ("purpose))]]", "purpose))]")); V["ff"]=r(V["ff"],(" "+"ff (\\ x [f0 [f0 x]])",""),("find (\\ k","ff (\\ x [f0 [f0 x]]) find (\\ k"))
V["eq-first-pred"] = r(B, ("(\\ k v c raw _", "(\\ p v c raw _"), ("[#equalsData [k h] v]", "[p h v]"), ("[find f0 [f0", "[find (\\ x [#equalsData [f0 x]]) [f0"), ("(\\ x x)", "#equalsData"), ("(\\ o (case "+PK+" datum [f0 o]))", "(\\ o w (case [#equalsData w [f0 o]] false "+PK+"))"))
V["time-after"] = r(B, (OLDLE, "false"), ("[#equalsData\n     "+T, "(let (T "+T), ("purpose))]]", "range))]])\n"), ("true])] unit)", "true])]) unit)"))
V["time-after"] = r(V["time-after"], ("(case signers [find", "[(case tag [#equalsData T] (\\ _ [#lessThanEqualsInteger [#unIData [f0 T]] [#unIData [f1 datum]]])) (case signers [find"))
V["time-after"] = r(V["time-after"], ("range))]])\n", "range))]])\n"),)
# generic check j instead of the flag, search returns the element
V["generic-j"] = r(B, ("(\\ k v c raw _", "(\\ k j v raw _"), ("(\\ z (case c (case "+CHK+" z) z))", "(\\ z (case [#equalsData [j h] [j z]] z))"), (RET, "h"),
  (FUN, "funded [#lessThanEqualsInteger [ada [#unValueData [f1 [f1 (case ins [find f0 (\\ x [f0 [f0 [f1 x]]]) [f0 purpose]])]]]]]"),
  ("[find (\\ o (case "+PK+" datum [f0 o]))]", "(\\ v r (case r error [find (\\ o (case "+PK+" datum [f0 o])) (\\ x x) v]))"),
  (T, "[f0 [f0 [f0 (case (case tag"), ("purpose))]]", "range))]]]"), ("[find (\\ x x) [f0 datum] true]", "[find (\\ x x) (\\ x x) [f0 datum]]"))
if __name__ == "__main__":
    sys.path.insert(0, str(R/"lab"))
    for n, s in V.items():
        p = H/(n+".src"); p.write_text(s)
        o = subprocess.run([sys.executable, str(R/"lab/cost.py"), str(p)], capture_output=True, text=True)
        print(n.ljust(26), (o.stdout.strip() or o.stderr.strip().splitlines()[-1]))
