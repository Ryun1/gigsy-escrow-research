"""Variants of base-11253 for Q48: each replaces the refund (R), the winner check, the tx step or the helpers."""
from pathlib import Path
H=Path(__file__).resolve().parent
OPEN=r"(\ k x (case (case [#unConstrData x] (\ u fs fs)) k))"
FIRST=r"[open (\ a u a)]"
SEARCH=r"(\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) (\ x x)))]))"
D="[#unIData [#headList dl]]"
S="[#unIData [first [first [first range]]]]"
LTE=f"[#lessThanEqualsInteger {S} {D}]"
R0=f"(case {LTE} tag)"
KEY=r"(case [#unConstrData [first w]] (\ kt (case kt #headList)))"
def LOCK(ctag="tag"): return r"[search [open (\ r res (case [#equalsData r own] false (case res [open (\ u money u (case [#unMapData rd] (\ h [search [#equalsData [#constrData "+ctag+r" [#mkCons w [#mkCons [#headList money] [#unListData (data 82d87980d87a80)]]]]] (case txr (\ u #headList))])))])))] ins]"
def A0(key=KEY): return f"(case [#equalsData {key} poster] {LOCK()})"
def BODY(a=None,r=R0): return r"(case [#unConstrData red] (\ tag fields (case fields (\ w "+(a or A0())+") "+r+")))"
def TX(body): return r"(case [#dropList 6 txr] (\ range g (case (case g [search [#equalsData poster]]) (\ rd u "+body+"))))"
def two(x,named): return f"[two {x}]" if named else f"[open [open {x}]]"
def PROG(tx,first=FIRST,named=False):
    datum=two(r"(\ poster dl u u (case "+tx+" error unit))",named)
    if named: datum=r"[two (\ poster dl u u (case "+tx+" error unit))]"
    else: datum=r"[open [open (\ poster dl u u (case "+tx+" error unit))]]"
    core=two(r"(\ ins txr cr (case cr (\ red more (case more [open (\ own opt u (case opt "+datum+"))]))))",named)
    b=f"(let (search {SEARCH}) {core})"
    if first: b=f"(let (first {first}) {b})"
    if named: b=r"(let (two (\ k [open [open k]])) "+b+")"
    return f"(let (open {OPEN}) {b})"
V={}
V["v0-base"]=PROG(TX(BODY()))
# v1: no first helper: both sides are opens, the refund's continuation eats three leftover tails
Aopen=r"[open (\ c u (case [#equalsData (case [#unConstrData c] (\ kt (case kt #headList))) poster] "+LOCK()+")) w]"
R1=r"[open [open [open (\ s u u u (case [#lessThanEqualsInteger [#unIData s] "+D+"] tag))]] range]"
V["v1-opens"]=PROG(TX(BODY(Aopen,R1)),first=None)
# v2: refund is a search that hits: the test is 'deadline < start' over the inputs, the hit eats the tag
R2=r"[search (\ u [#lessThanInteger "+D+" "+S+"]) ins tag]"
V["v2-searchhit"]=PROG(TX(BODY(r=R2)))
# v3: bound type read eagerly on the way to the signers (it always exists), only the last step is lazy
TX3=lambda body: r"(case [#dropList 6 txr] [open [open (\ bt u u g (case (case g [search [#equalsData poster]]) (\ rd u "+body+")))]])"
V["v3-eagerbound"]=PROG(TX3(BODY(r=f"(case [#lessThanEqualsInteger [#unIData [first bt]] {D}] tag)")))
# v4 (inexact: refuses negative deadlines, takes Constr 0 [] as a refund): CBOR order of Constr tag [deadline] and Constr 1 [start]
R4="[#lessThanByteString [#serialiseData [#constrData tag dl]] [#serialiseData [first [first range]]]]"
V["UNSAFE-v4-serialise"]=PROG(TX(BODY(r=R4)))
# v5 (unsafe: Constr 1 [fake range] refunds early): one body G for (winner, rest) and (lower bound's parent, fields)
G=(r"(\ x (case (case [#unConstrData [first x]] (\ kt fs (case tag [#equalsData poster [#headList fs]] [#lessThanEqualsInteger [#unIData [#headList fs]] "+D+r"]))) (case tag "+LOCK("tag").replace("mkCons w","mkCons x")+r" (\ x x))))")
V["UNSAFE-v5-onebody"]=PROG(TX(r"(case [#unConstrData red] (\ tag fields (let (g "+G+") (case fields g [g [first range] fields]))))"))
# v6: 'both false' shared, operands chosen by the redeemer
V["v6-sharedfalse"]=PROG(TX(r"(case [#unConstrData red] (\ tag fields (case (case fields (\ w u [#equalsData "+KEY+" poster]) "+LTE+r") (case fields (\ w "+LOCK()+") tag))))"))
# v7: range fetched only by the refund
V["v7-lazyfetch"]=PROG(r"(case (case [#dropList 7 txr] [search [#equalsData poster]]) (\ rd u "+BODY(r=R0.replace("range","[#headList [#dropList 6 txr]]"))+"))")
# v8: open twice as a helper
V["v8-open2"]=PROG(TX(BODY()),named=True)
V["v9-open2-nofirst"]=PROG(TX(BODY(Aopen,r"[two [open (\ s u u u (case [#lessThanEqualsInteger [#unIData s] "+D+"] tag))] range]")),first=None,named=True)
if __name__=="__main__":
    for k,v in V.items(): (H/f"{k}.src").write_text(v+"\n")
