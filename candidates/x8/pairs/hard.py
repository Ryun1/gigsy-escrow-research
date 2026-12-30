"""The two harder planted tests. Cuts chosen as for pair (a): the case that judges, and in each branch the code round its kept check; for p5 also the place that uses `extra`."""
import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent)); from mark import *
D=R/"candidates/y0/mix/plant/src"; p3=(D/"p3-range.src").read_text(); p5=(D/"p5-nil.src").read_text()
def out(n,s): (H/f"{n}.src").write_text(s); (H/f"{n}.tok").write_text(" ".join(tok.tok(uplc.parse(s)))+"\n")
out("p3",p3); out("p5",p5); out("nil",(R/"candidates/r3-orch/snap6-built.src").read_text())
out("p3m",rep(p3,("(case (case [#unMapData (case g","[1001 (case [2000 (case [#unMapData (case g"),(")))) error unit)","))))] error unit)]"),
 ("(\\ w extra rest [(case [#equalsData","[1002 (\\ w extra rest [(case [2000 [#equalsData"),("poster] #chooseList) extra rest range])","poster]] #chooseList) extra rest range])]"),
 ("(\\ _ [[open [open [open","[1003 (\\ _ [[2000 [open [open [open"),("tag))]]] range]))","tag))]]]] range])])")))
out("p5m",rep(p5,("(case [(case [#unConstrData red]","[1001 (case [[2000 (case [#unConstrData red]"),("(\\ _ tag))))) [#unMapData (case g [search [#equalsData poster]])]] error unit)","(\\ _ tag))])))] [2000 [#unMapData (case g [search [#equalsData poster]])]]] error unit)]"),
 ("(\\ w extra (case [#equalsData poster","[1002 (\\ w extra (case [2000 [#equalsData poster"),("#dropList)]] #tailList))","#dropList)]]] #tailList))]"),
 ("(case [#lessThanEqualsInteger [#unIData (case","[1003 (case [2000 [#lessThanEqualsInteger [#unIData (case"),("[#unIData [#headList dl]]] (\\ _ tag))","[#unIData [#headList dl]]]] (\\ _ tag))"),
 ("[#constrData tag extra]","[1004 [#constrData tag extra]]")))
print("ok")
