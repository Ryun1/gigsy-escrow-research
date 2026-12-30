"""H: G with the refund's budget repaired. The signers are checked first, outside; the test asks for the own input only on an award, so a refund ends at the first input."""
from gen import *
import re
def H(eq_first=True):
    pay=PAY(r"[open (\ _ #headList) [#headList res]]").replace("constrData kt","constrData tag")
    h=r"[[search %s %s] (case [#unConstrData (case [#unConstrData w] (\ _ #headList))] #dropList)]"%(pay,OUTS)
    aw=r"(\ w extra (case [#equalsData r own] false (case [#equalsData poster %s] (case extra error rest))))"%h
    rf=r"[[open [open [open (\ s _ _ _ %s)]]] range]"%LT.replace("fields","tag")
    t=r"[open (\ r res (case [#unConstrData red] (\ tag fields (case fields %s %s))))]"%(aw,rf)
    b=r"(case [#dropList 6 txr] (\ range g (case [#unMapData (case g [search [#equalsData poster]])] (\ _ rest [(\ _ unit) [search %s ins]]))))"%t
    return let(OPEN+" "+SEARCH,r"[open [open (\ ins txr cr (case cr (\ red more (case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ %s)]]))]))))]]"%b)
out("h-refund-early.src",H())
def H2():
    "H with s1's record for `no datum` (tag and extra proved by the payment) and the lower bound's own tail as [None]"
    pay=PAY(r"[open (\ _ #headList) [#headList res]]").replace("constrData kt","constrData tag").replace(NN,"[#mkCons [#constrData tag extra] closed]")
    h=r"[[search %s %s] (case [#unConstrData (case [#unConstrData w] (\ _ #headList))] #dropList)]"%(pay,OUTS)
    aw=r"(\ w extra (case [#equalsData r own] false (case [#equalsData poster %s] rest)))"%h
    rf=r"[[open (\ s _ %s)] bnd]"%LT.replace("fields","tag")
    t=r"[open (\ r res (case [#unConstrData red] (\ tag fields (case fields %s %s))))]"%(aw,rf)
    b=r"(case [#dropList 6 txr] [open [open (\ bnd closed _ g (case [#unMapData (case g [search [#equalsData poster]])] (\ _ rest [(\ _ unit) [search %s ins]])))]])"%t
    return let(OPEN+" "+SEARCH,r"[open [open (\ ins txr cr (case cr (\ red more (case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ %s)]]))]))))]]"%b)
out("h2-refund-early-s1.src",H2())
def I_():
    "only the award nested in the lock's test (refund untouched)"
    pay=PAY(r"[open (\ _ #headList) [#headList res]]")
    t=r"[open (\ r res (case [#equalsData r own] false [(\ _ true) [search %s %s]]))]"%(pay,OUTS)
    aw=r"(case fields (\ w (case [#equalsData (case %s (\ kt [search %s ins])) poster] #chooseList)))"%(KTS,t)
    return CTL().replace(award("[search %s %s]"%(PAY(VAL),OUTS)),aw)
s=I_(); assert s!=CTL(); out("i-award-nested.src",s)
