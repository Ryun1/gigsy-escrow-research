"""Round 2 design study: prices alternative RULES, not Round 1 entries. None of these may be posted to Round 1.
Every design: poster signs; award pays the winner the whole locked value; refund only strictly after the deadline."""
import sys; sys.path[:0]=['lab','candidates/auto']
import uplc, cost, math
from ctx import *
def tx(outs,red,own=ref(5),first=True,lock=100,lo=None,hi=None,signers=("poster",),extra_in=(),reds=None,d=None,val=None):
    d=d or datum(); me=(own,C(0,addr("contract"),val or value(lock*ADA),C(2,d),C(1))); coin=(ref(9 if first else 1),out("poster",77*ADA))
    ins=sorted([me,coin,*extra_in],key=lambda p:p[0][1][1][0][1]); ix=[r for r,_ in ins].index(own)
    r=red(ix) if callable(red) else red
    t=C(0,L(*[C(0,a,b) for a,b in ins]),L(),L(*outs),I(200_000),M(),L(),M(),rng(lo,hi),L(*sorted([h28(KEYS[s]) for s in signers],key=lambda b:b[1])),
        M(*(reds(own,r) if reds else [(C(1,own),r)])),M(),B(b"\x09"*32),M(),L(),C(1),C(1))
    return C(0,t,r,C(1,own,C(0,d)))
def awards(pay,red):
    R=[]
    for lock,who,lo,hi in [(100,"builder",None,None),(100,"builder",DEADLINE-HOUR,DEADLINE),(7000,"builder",None,None),(100,"thief",None,None),(100,"builder",None,None),(100,"builder*",None,None)]:
        for f in (True,False): R.append(tx([pay(who,lock),out("poster",76*ADA)],red,first=f,lock=lock,lo=lo,hi=hi))
    return R
if __name__=="__main__":
    F0="f0 (\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1="f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
    HEAD="(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose _ (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range rest "
    TAIL="))))))))))"
    REF="(case [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]] unit)"
    SIGN="(case (case rest (\\ s _ [#equalsData [#headList [#unListData s]] [f0 datum]])) error %s)"
    # solo: exactly one redeemer in the transaction; first output pays; award redeemer is [input index], refund is []
    SOLO="(case (case [#dropList 2 rest] (\\ x _ x)) error %s)"
    own="(case (case ins (\\ i _ [#dropList [#unIData ix] [#unListData i]])) (\\ own _ %s))"
    o0="(case (case ins (\\ _ #tailList)) (\\ os _ (case [#unListData os] (\\ o _ %s))))"
    body=lambda chk: own%("(case [#equalsData [f0 own] [f0 purpose]] error "+o0%chk+")")
    VAL="(case [#equalsData [f1 o] [f1 [f1 own]]] error %s)"; NOTME="(case [#equalsData [f0 [f0 [f0 o]]] [f0 datum]] unit)"
    TAG="(case [#equalsData [f0 [#headList [#dropList 2 (case [#unConstrData o] (\\ _ f f))]]] [f0 purpose]] error %s)".replace("(\\ _ f f)","(\\ _ f f)")
    solo1="(case (case rest (\\ _ q (case q (\\ rs _ (case [#unMapData rs] (\\ _ m m)))))) error %s)"
    D={}
    let=lambda b:"(\\ ctx (let ("+F0+" "+F1+") "+HEAD+"(let (datum [f0 [f1 purpose]]) "+b+")"+TAIL+"))"
    D["solo"]=let(SIGN%(f"(case [#unListData red] (\\ ix _ {solo1%body(VAL%NOTME)}) {REF})"))
    D["tagged"]=let(SIGN%(f"(case [#unListData red] (\\ ix _ {body(TAG%(VAL%NOTME))}) {REF})"))
    for n,s in D.items(): open(f"candidates/round2/{n}.src","w").write(s+"\n")
    red=lambda i:L(I(i)); tag=lambda who,l:C(0,addr(who),value(l*ADA),C(2,ref(5)),C(1)); plain=lambda who,l:out(who,l*ADA)
    for n,p in (("solo",plain),("tagged",tag)):
        t=uplc.parse(open(f"candidates/round2/{n}.src").read())
        r=[uplc.evaluate(t,c) for c in awards(p,red)]; print(n,[x[0] for x in r][:3])
        try: s=cost.score(t,awards(p,red)); print("  ",s)
        except AssertionError as e: print("  bad",e)
