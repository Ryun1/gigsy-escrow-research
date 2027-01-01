# time-lock variants
import pathlib
G="(\\ p [#unConstrData (case p (\\ _ #headList))])"
def first(TX,RP,wrap,F="(\\ x r s (case [#equalsData x owner] [(case r s) s] unit))"):
    # range test hands back #headList, which takes the signers
    b=f"""(case (case [g (case {RP} (\\ _ g))] #dropList) (\\ owner d [(\\ s [(case [#unListData (case (case {TX} (\\ _ [#dropList 7])) (\\ range (case [#lessThanInteger [#unIData (case [g [g [#unConstrData range]]] (\\ _ #headList))] [#unIData [#headList d]]] #headList)))] s) s]) {F}]))"""
    return f"(\\ c [(\\ g {wrap(b)}) {G}])"
def wait(TX,RP,wrap):
    b=f"""(case (case {TX} (\\ _ [#dropList 7])) (\\ range more (case [#lessThanInteger [#unIData (case [g [g [#unConstrData range]]] (\\ _ #headList))] [#unIData (case (case [g (case {RP} (\\ _ g))] #dropList) (\\ owner [(\\ s [(case [#unListData [#headList more]] s) s]) (\\ x r s (case [#equalsData x owner] [(case r s) s] #headList))]))]] unit)))"""
    return f"(\\ c [(\\ g {wrap(b)}) {G}])"
I=lambda b:b
OUT={}
for n,k in (("f",first),("w",wait)):
    # A: context opened twice
    OUT[n+"A"]=k("[g [#unConstrData c]]","[g (case [#unConstrData c] (\\ _ #tailList))]",I)
    # B: field list named once, first by headList, rest straight into g
    OUT[n+"B"]=k("[#unConstrData [#headList fs]]","(case fs (\\ _ g))",lambda b:f"(case [#unConstrData c] (\\ _ fs {b}))")
    # C: the pair named, g on the pair gives the transaction
    OUT[n+"C"]=k("[g q]","[g (case q (\\ _ #tailList))]",lambda b:f"[(\\ q {b}) [#unConstrData c]]")
    # D: present
    OUT[n+"D"]=k("[#unConstrData tx]","[g rp]",lambda b:f"(case (case [#unConstrData c] #dropList) (\\ tx rp {b}))")
    # E: tx named, purpose from c
    OUT[n+"E"]=k("[g [#unConstrData c]]","(case (case [#unConstrData c] #dropList) (\\ _ g))",I)
for n,s in OUT.items(): pathlib.Path(f"tl-{n}.src").write_text(s+"\n")
