"""The base with one check dropped at a time: how many bits each check costs, and whether something else implies it."""
import mk
from pathlib import Path
C,FT,KB,I,P,K,L,F=mk.CONST,"","",mk.inputs,mk.pay,mk.KEYB,mk.late,"[first [first [first range]]]"
def prog(sig=mk.SIG, eq="(case [#equalsData {k} poster] {i})", k=K, i=None, ref=None, tag="tag", red=None):
    i=i or I(P(tag,C)); aw=eq.format(k=k,i=i); body=red or mk.disp(aw, ref or L(F))
    return mk.OPEN%mk.FIRST.replace("MAIN",mk.main("(\\ range g BODY)",sig%body))
M={}
M["signer"]=prog(sig="(case g (\\ sg ds (case ds (\\ rd u4 %s))))")
M["red-tag-award"]=prog(tag="0")
M["red-extra-fields"]=mk.OPEN%mk.FIRST.replace("MAIN",mk.main("(\\ range g BODY)",mk.SIG%("(case [#unConstrData red] (\\ tag fields (case fields (\\ w ft (case [#equalsData %s poster] %s)) %s)))"%(K,"["+I(P('tag',C))+" ft]",L(F))))).replace("["+I(P('tag',C))+" ft]","["+I(P('tag',C))+" [#dropList 9 ft]]")
M["winner-kind"]=prog(k="[first [first w]]")
M["winner-not-poster"]=prog(eq="{i}")
CORE="(case res [open (\\ ad money nil %s)])"
SEARCH="[search [open (\\ r res %s)] ins]"
PAY="[search "+P('tag',C)+" (case txr (\\ u5 #headList))]"
ONE="(case [#unMapData rd] (\\ e "+PAY+"))"
OWN="(case [#equalsData r own] false %s)"
assert SEARCH%(OWN%(CORE%ONE))==I(P('tag',C))
# with no one-entry check there is no empty tail to hand back, so the payment search is given the redeemer's own [] (its tail)
M["one-redeemer"]=prog(i=SEARCH%(OWN%(CORE%("["+PAY+" nil]"))))
M["own-ref"]=prog(i=SEARCH%(CORE%ONE))
M["refund-tag"]=prog(ref=L(F,"1"))
M["refund-time"]=prog(ref="tag")
if __name__=="__main__":
    for n,s in M.items(): (mk.H/f"UNSAFE-drop-{n}.src").write_text(s+"\n")
