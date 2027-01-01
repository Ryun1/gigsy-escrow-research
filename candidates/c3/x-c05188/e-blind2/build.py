"""builds frames from one trunk: build.py prints the price of each named award branch (AW) under the '#headList hit' search"""
import sys; R="/Users/xxxx/auto-research/gigsy-escrow-research/"; sys.path[:0]=[R+"candidates/c3/x-c05188/fractions"]
import price
C=price.scored("escrow"); H=R+"candidates/c3/x-c05188/e-blind2/"
OPEN="(\\ k x (case [#unConstrData x] (\\ _ l (case l k))))"
GH="(\\ t d [(\\ g (case [#unListData d] [g g])) (\\ s x r (case [t x] (case r [s s]) #headList))])"
RF="(case t error [#lessThanEqualsInteger [#unIData (case [#unConstrData ext] (\\ _ #headList))] [#unIData [#headList d]]])"
Q="(case [#unMapData reds] (\\ _ #chooseList))"
OUTS="(case tr (\\ _ #headList))"
def exp(V): return "[#equalsData [#constrData t [#mkCons w [#mkCons %s [#mkCons [#constrData t e] cl]]]]]"%V
def prog(aw,rf=RF,g=GH,o=OPEN,wrap=lambda x:"(case %s unit)"%x,extra=""):
    return """(let (o %s G %s %s)
 [o [o (\\ ins tr ri (case ri (\\ red inf (case inf [o (\\ ref sm _ (case sm [o [o (\\ c d _ _
  (case [#dropList 6 tr] [o [o (\\ ext cl _ sr (let (reds (case sr [G [#equalsData c]]))
   %s))]]))]]))]))))]])"""%(o,g,extra,wrap("(case [#unConstrData red] (\\ t f (case f (\\ w e %s) %s)))"%(aw,rf)))
def show(n,s,keep=True):
    r=price.price(s,C); print(n, r and (r[0],round(r[1],1),round(r[2],2),"smooth",round(5.5*r[0]+r[1],1)))
    if keep: open(H+n+".src","w").write(s+"\n")
INR="[G [o (\\ j res (case [#equalsData j ref] false (constr 1 res)))] ins]"
S="(\\ _ #headList)"
if __name__=="__main__":
    drop=lambda cr:"(case [#unConstrData %s] #dropList)"%cr
    V0="[o %s [#headList res]]"%S
    show("B2",prog("[#equalsData c [G %s %s %s]]"%(exp("[o %s %s]"%(S,INR)),OUTS,drop("[o %s w]"%Q))))
    # D: the input search gives the winner's key, the payment search opens the winner's credential
    OUT="[G %s %s]"%(exp("(case res [o (\\ _ vl _ (case vl %s))])"%Q),OUTS)
    show("D",prog("[#equalsData c [G [o (\\ j res (case [#equalsData j ref] false (constr 1 %s)))] ins]]"%drop("(case [#unConstrData w] (\\ _ %s))"%OUT)))
    OUT="[G %s %s]"%(exp("[#headList (case res [o (\\ _ %s)])]"%Q),OUTS)
    show("D2",prog("[#equalsData c [G [o (\\ j res (case [#equalsData j ref] false (constr 1 %s)))] ins]]"%drop("(case [#unConstrData w] (\\ _ %s))"%OUT)))
    OUT="[G %s %s]"%(exp(V0),OUTS)
    show("D3",prog("[#equalsData c [G [o (\\ j res (case [#equalsData j ref] false (constr 1 %s)))] ins]]"%drop("[%s [o %s w]]"%("(\\ a a)",Q))),False)
    # OUT opens the credential, Q takes the key
    OUT="[G %s %s]"%(exp("[o %s %s]"%(S,INR)),OUTS)
    show("B3",prog("[#equalsData c (case %s %s)]"%(drop("(case [#unConstrData w] (\\ _ %s))"%OUT),Q)))
