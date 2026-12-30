"""Q103: writes the walker variants. Pieces are 11,038's own text unless a variant says otherwise."""
from pathlib import Path
W=Path(__file__).resolve().parent
def out(n,s): (W/n).write_text(" ".join(s.split())+"\n")
KN=r"(\ p [p p])"
SEARCH=r"search (\ test raw (case [#unListData raw] [%s (\ s h t (case [test h] (case t [s s]) #headList))]))"%KN
SK=r"search (\ test k raw (case [#unListData raw] [%s (\ s h t (case [test h] (case t [s s]) k))]))"%KN
SID=SEARCH.replace("#headList",r"(\ z z)")
OPEN=r"open (\ k x (case [#unConstrData x] (\ _ fs (case fs k))))"
KTS=r"[#unConstrData (case [#unConstrData w] (\ _ #headList))]"
NN="[#unListData (data 82d87980d87a80)]"
PAY=lambda v:"[#equalsData [#constrData kt [#mkCons w [#mkCons %s %s]]]]"%(v,NN)
TI=r"[open (\ r res (case [#equalsData r own] false (constr 1 res)))]"
LT="(case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] fields)"
def let(d,b): return "(let (%s) %s)"%(d,b)
def award(pay): return r"(case fields (\ w (case [#equalsData (case %s (\ kt %s)) poster] #chooseList)))"%(KTS,pay)
def split(aw,rf): return r"(case [#unConstrData red] (\ tag fields (case tag %s %s)))"%(aw,rf)
VAL=r"[open (\ _ #headList) [search %s ins]]"%TI
OUTS=r"(case txr (\ _ #headList))"
# control: 11,038 put together from the pieces
CTL=lambda: let(SEARCH+" "+OPEN, r"[open [open (\ ins txr cr (case cr (\ red more (case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ (case [#dropList 6 txr] (\ range g (case [(case [#unMapData (case g [search [#equalsData poster]])] (\ _ %s)) range] error unit))))]]))]))))]]"%split(award("[search %s %s]"%(PAY(VAL),OUTS)),r"(\ _ [open [open [open (\ s _ _ _ %s)]]])"%LT))
out("control.src",CTL())
# A: spread. One fold hands every field of a record to one function of many arguments; no tails anywhere but the datum's.
ALL=r"all (\ k x (case [#unConstrData x] (\ _ [%s (\ s k l (case l (\ h t [s s [k h] t]) k)) k])))"%KN
TIA=r"[all (\ r o (case [#equalsData r own] false (constr 1 o)))]"
def A(tx,sigs,reds,outs,defs=ALL,allkt=KTS):
    aw=award("[search %s %s]"%(PAY(r"[all (\ _ v _ _ v) [search %s ins]]"%TIA),outs)).replace('[#equalsData (case [#unConstrData (case','[#equalsData [#headList (case [#unConstrData (case').replace(' poster] #chooseList','] poster] #chooseList')
    rf=r"(\ _ _ [all [all [all (\ s _ _ %s)]] range])"%LT
    return tx%(r"[all (\ own [all (\ d (case [#unConstrData d] (\ _ ds (case ds (\ poster dl (case [(case [#unMapData %s] (\ _ %s)) [search [#equalsData poster] %s ins]] error unit))))))])]"%(reds,split(aw,rf),sigs))
out("a-spread.src",let(SID+" "+ALL,A(r"[all [all (\ ins _ outs _ _ _ _ range sigs reds _ _ _ _ _ _ red %s)]]","sigs","reds","outs")))
# A2: the same fold for every record except the transaction, which is read with one case and dropList
A2T=r"[all (\ tx red %s)]"
body=A("%s","[#headList g]","[#headList m]",OUTS)
body=body.replace("(case [(case [#unMapData","(case [(case [#unMapData")
out("a2-spread-not-tx.src",let(SID+" "+ALL,r"[all (\ tx red (case [#unConstrData tx] (\ _ l (case l (\ ins txr (case [#dropList 6 txr] (\ range g %s)))))))]"%body.replace("[#unMapData [#headList m]]","[#unMapData [#headList (case g [search [#equalsData poster]])]]").replace("[search [#equalsData poster] [#headList g] ins]","range").replace("(\\ _ _ [all [all [all","(\\ _ [all [all [all").replace("]] range])","]]])")))
# B: go to field n of the transaction and search it, one function (index, test); the hit still gets the rest of the fields
SN=r"search (\ test n (case [#dropList n l] (\ raw _ (case [#unListData raw] [%s (\ s h t (case [test h] (case t [s s]) #headList))]))))"%KN
def B():
    aw=award("[search %s 2]"%PAY(r"[open (\ _ #headList) [search %s tag]]"%TI)).replace("#chooseList)","[#chooseList Z])") 
    aw=award("[search %s 2]"%PAY(r"[open (\ _ #headList) [search %s tag]]"%TI))
    rf=r"(\ _ _ (case [#dropList 7 l] [open [open [open (\ s _ _ _ _ %s)]]]))"%LT
    return let(OPEN,r"[open (\ txd cr (case [#unConstrData txd] (\ _ l %s)))]"%let(SN,r"(case cr (\ red more (case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ (case [(case [#unMapData [search [#equalsData poster] 8 [#dropList 9 l]]] (\ _ %s)) red] error unit))]]))])))"%split(aw,rf)))
out("b-goto.src",B())
# C: hand-on search: a hit runs a continuation on (what the test found, the rest of the fields); the input search leads, for awards and refunds
def C():
    aw=award("[search %s #headList %s]"%(PAY(r"[open (\ _ #headList) [#headList res]]"),OUTS))
    rf=r"(\ _ [open [open [open (\ s _ _ _ %s)]]])"%LT
    b=r"(case [#dropList 6 txr] (\ range g (case [(case [#unMapData (case g [search [#equalsData poster] #headList])] (\ _ %s)) range] error unit)))"%split(aw,rf)
    return let(SK+" "+OPEN,r"[open (\ txd cr (case cr (\ red more (case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ [open [search %s (\ res txr %s)] txd])]]))]))))]"%(TI,b))
out("UNSAFE-c-handon.src",C())
# D: one descent for outputs then signers on an award; a refund jumps to the signers. sig = the shared signer search, waiting for its continuation
def D():
    aw=r"""(case fields (\ w (case %s (\ kt kfs (case [#equalsData [#headList kfs] poster]
      [(case txr (\ _ os (case os [search %s (\ _ q (case [#dropList 4 q] [sig (\ m _ (case [#unMapData m] (\ _ #chooseList)))]))])))])))))"""%(KTS,PAY(VAL.replace("%s ins"%TI,"%s #headList ins"%TI)))
    aw=aw.replace("[(case txr","(case txr").replace("])))])))))","]))))))))")
    return aw
def D2():
    aw=(r"(case fields (\ w (case %s (\ kt kfs (case [#equalsData [#headList kfs] poster] (case txr (\ _ os (case os [search %s (\ q (case [#dropList 5 q] [sig (\ m (case [#unMapData [#headList m]] (\ _ RET)))]))]))))))))"
        %(KTS,PAY(VAL.replace("search %s ins"%TI,"search %s #headList ins"%TI)))).replace("RET",r"#chooseList")
    rf=r"(\ _ (case [#dropList 6 txr] (\ range g (case g [sig (\ _ [open [open [open (\ s _ _ _ %s)]] range])]))))"%LT
    return let(SK+" "+OPEN,r"[open [open (\ ins txr cr (case cr (\ red more (case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ %s)]]))]))))]]"%let("sig [search [#equalsData poster]]","(case [%s red] error unit)"%split(aw,rf)))
out("d-outs-signers.src",D2())
# E: two: opens a record and hands on its first two fields and the tail
TWO=r"two (\ k x (case [#unConstrData x] (\ _ fs (case fs (\ a t (case t [k a]))))))"
# G: the lock's input search is outermost and the whole contract is its test's answer; the search's own case replaces `case .. error unit`
def G(val=r"[open (\ _ #headList) [#headList res]]"):
    aw=award("[search %s %s]"%(PAY(val),OUTS))
    rf=r"(\ _ [open [open [open (\ s _ _ _ %s)]]])"%LT
    b=r"(case [#dropList 6 txr] (\ range g [(case [#unMapData (case g [search [#equalsData poster]])] (\ _ %s)) range]))"%split(aw,rf)
    t=r"[open (\ r res (case [#equalsData r own] false %s))]"%b
    return let(SEARCH+" "+OPEN,r"[open [open (\ ins txr cr (case cr (\ red more (case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ [(\ _ unit) [search %s ins]])]]))]))))]]"%t)
out("UNSAFE-g-nested.src",G())
