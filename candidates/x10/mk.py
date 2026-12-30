"""Builds the x10 variants from pieces. Run from the repo root."""
import sys
from pathlib import Path
H=Path(__file__).resolve().parent
FIRST="[(\\ first [(\\ search MAIN) (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) (\\ x x)))]))]) [open (\\ a u a)]]"
NOFIRST="[(\\ search MAIN) (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) (\\ x x)))]))]"
OPEN="[(\\ open %s) (\\ k x (case (case [#unConstrData x] (\\ u fs fs)) k))]"
def main(range_branch, body): return ("[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt u1 (case opt [open [open (\\ poster dl u2 u3 "
   "(case (case [#dropList 6 txr] "+range_branch.replace("BODY",body)+") error unit))]]))]))))]]")
SIG="(case (case g [search [#equalsData poster]]) (\\ rd u4 %s))"
KEY="[#headList (case [#unConstrData [first w]] #dropList)]"
KEYB="(case [#unConstrData [first w]] (\\ kt (case kt #headList)))"
def pay(tag, tail): return f"[#equalsData [#constrData {tag} [#mkCons w [#mkCons [#headList money] {tail}]]]]"
CONST="[#unListData (data 82d87980d87a80)]"
def inputs(p, own="own"): return ("[search [open (\\ r res (case [#equalsData r "+own+"] false (case res [open (\\ ad money nil (case [#unMapData rd] (\\ e [search "+p+" (case txr (\\ u5 #headList))])))])))] ins]")
def disp(award, refund): return f"(case [#unConstrData red] (\\ tag fields (case fields (\\ w {award}) {refund})))"
def late(s, q="tag"): return f"(case [#lessThanEqualsInteger [#unIData {s}] [#unIData [#headList dl]]] {q})"
V={}
def V4():
    b=OPEN%FIRST.replace("MAIN",main("(\\ range g BODY)",SIG%disp(f"(case [#equalsData {KEYB} poster] {inputs(pay('tag',CONST))})",R4)))
    return b.replace("(case (case [#dropList 6 txr]","[(\\ l (case (case [#tailList l]").replace(" error unit))]]))]"," error unit)) [#dropList 5 txr]])]]))]")
# control: the base, in these names
V["c-base"]=OPEN%FIRST.replace("MAIN",main("(\\ range g BODY)",SIG%disp(f"(case [#equalsData {KEYB} poster] {inputs(pay('tag',CONST))})",late("[first [first [first range]]]"))))
# 1: no constant. None = the lower bound's closure (always True), NoDatum = Constr tag []
NT="[#mkCons [#constrData tag nil] none]"
V["v1-closure-none"]=OPEN%FIRST.replace("MAIN",main("[open [open (\\ bt none up g BODY)]]",SIG%disp(f"(case [#equalsData {KEY} poster] {inputs(pay('tag',NT))})",late("[first bt]"))))
V["v1b-closure-none-award-only"]=OPEN%FIRST.replace("MAIN",main("(\\ range g BODY)",SIG%disp(f"(case [#equalsData {KEY} poster] {inputs(pay('tag','[#mkCons [#constrData tag nil] (case [#unConstrData [first range]] (\\ u6 #tailList))]'))})",late("[first [first [first range]]]"))))
# 2: branch on the redeemer's tag; the winner's tag is the payment's constructor
AW2=f"(case tag (case fields (\\ w (case [#equalsData [#headList (case [#unConstrData [first w]] (\\ kt {inputs(pay('kt',CONST))}))] poster] (\\ x x)))) {late('[first [first [first range]]]','fields')})"
V["v2-kt-constructor"]=OPEN%FIRST.replace("MAIN",main("(\\ range g BODY)",SIG%f"(case [#unConstrData red] (\\ tag fields {AW2}))"))
# 3: own reference from the lone redeemers entry's key
I3="(case [#unMapData rd] (\\ e [search [open (\\ r res (case [#equalsData r (case e (\\ k v [first k]))] false (case res [open (\\ ad money nil [search "+pay('tag',CONST)+" (case txr (\\ u5 #headList)) nil])])))] ins]))"
V["v3-own-from-map"]=OPEN%FIRST.replace("MAIN",main("(\\ range g BODY)",SIG%disp(f"(\\ ft (case [#equalsData {KEYB} poster] (case {I3} error ft)))",late("[first [first [first range]]]")))).replace("(\\ own opt u1","(\\ u0 opt u1")
# 4: refund's tag picks the range out of [withdrawals, range, signers, ..], where every other place has the wrong shape
R4="(case [#lessThanInteger [#unIData [#headList dl]] [#unIData [first [first [first [#headList [#dropList tag l]]]]]]] error fields)"
V["v4-tag-index"]=V4()
for n,s in V.items(): (H/(n+".src")).write_text(s+"\n")
