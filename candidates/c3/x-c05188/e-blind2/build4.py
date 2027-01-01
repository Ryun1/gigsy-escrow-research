"""frame Z squeezed: rows of alternatives for each part"""
from build3 import *
import itertools
fw=["(case [#unConstrData w] (\\ _ #headList))","[o (\\ a _ a) w]"]
opens=[OPEN,"(\\ k x (case (case [#unConstrData x] (\\ _ l l)) k))","(\\ k x (case [#sndPair [#unConstrData x]] k))"]
names=["","S (\\ _ #headList)"]
res=[]
for o,n,a in itertools.product(opens,names,(1,2)):
    if a==1: aw="(case [#equalsData c [G %s %s %s]] zm)"%(exp(Vs),OUTS,drop(FW))
    else:
        OUT="[G %s %s]"%(exp("[o %s [#headList res]]"%S),OUTS)
        aw="(case [#equalsData c [G [o (\\ j res (case [#equalsData j ref] false (constr 1 %s)))] ins]] zm)"%drop("(case [#unConstrData w] (\\ _ %s))"%OUT)
    s=progZ(aw)
    if n: s=s.replace("(\\ _ #headList)","S"); s=s.replace("(let (o ","(let (S (\\ _ #headList) o ",1)
    s=s.replace(OPEN,o)
    r=price.price(s,C); res.append((round(r[2],2),r[0],round(r[1],1),opens.index(o),n[:1],a))
for r in sorted(res): print(r)
