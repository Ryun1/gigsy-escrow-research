"""Marks the first four areas of base-11038 (the coordinator's order) for --areas; then planted tests are separate."""
import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent)); from mark import *
s=rep(B["s"],("(\\ range g (case [(case","(\\ range g [1101 (case [(case"),("range] error unit)","range] error unit)]"),("poster] #chooseList)","poster] [1101 #chooseList])"),
 ("(case tag (case fields","[1102 (case [1102 tag] (case [1102 fields]"),("(case [#unConstrData red] (\\ tag","(case [1102 [#unConstrData red]] (\\ tag"),
 ("(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))]","(case [1103 [#unConstrData (case [#unConstrData w] (\\ _ #headList))]]"),("[#constrData kt","[1103 [#constrData kt]"),
 ("(\\ _ [open [open [open (\\ s","(\\ _ [1104 [open [open [open (\\ s"),("dl]]] fields))]]])","dl]]] fields))]]]])]"))
s=s.replace("[1103 [#constrData kt]","[[1103 #constrData] [1103 kt]")
open(H/"areas.src","w").write(s); (H/"areas.tok").write_text(" ".join(tok.tok(uplc.parse(s)))+"\n"); print("ok")
