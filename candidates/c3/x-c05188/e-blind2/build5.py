"""frames A and C with the index-1 ending, a few ways each; keeps the cheapest right-looking one as A2 / C4"""
from build3 import *
import build2 as b2
GZ="(\\ t d z [(\\ g (case [#unListData d] [g g])) (\\ s x r (case [t x] (case r [s s]) z))])"
FW="(case [#unConstrData w] (\\ _ #headList))"
Vn="[o %s [#headList res]]"%S
h0="[#headList %s]"%drop(FW)
out=[]
def add(n,s):
    r=price.price(s,C); out.append((n,r and (round(r[2],2),r[0],round(r[1],1)),s))
trunkA=lambda aw,rf,wrap:prog(aw,rf,g=GZ,wrap=wrap)
def fixA(s,mapped):
    a="(let (reds (case sr [G [#equalsData c]]))"
    if mapped: s=s.replace(a,"(case (case sr [G [#equalsData c]]) (\\ reds _ (case [#unMapData reds] (\\ p zm"); return s.replace(" unit)"," unit))))",1)
    s=s.replace(a,"(case (case sr [G [#equalsData c]]) (\\ reds _"); return s.replace(" unit)"," unit))",1)
w1=lambda x:"(case %s error unit)"%x; w0=lambda x:"(case %s unit)"%x
rf1="(case %s t)"%LTE
Tin=lambda o:"[o (\\ j res (case [#equalsData j ref] false %s))]"%o
OUTz=lambda z:"[G %s %s %s]"%(exp(Vn),OUTS,z)
add("A-map-trunk",fixA(trunkA("(case [#equalsData c %s] [G %s ins zm])"%(h0,Tin(OUTz("e"))),rf1,w1),True))
OUTp="(case [#unMapData reds] (\\ _ [G %s %s]))"%(exp(Vn),OUTS)
add("A-ends-e",fixA(trunkA("(case [#equalsData c %s] [G %s ins e])"%(h0,Tin(OUTp)),rf1,w1),False))
add("A",fixA(trunkA("[G %s ins [#equalsData c %s]]"%(Tin(OUTp),h0),RF,w0),False))
QA="[#headList (case [#unConstrData [o %s w]] #dropList)]"%Q
add("A-Q",fixA(trunkA("[G %s ins [#equalsData c %s]]"%(Tin(OUTz("e")),QA),RF,w0),False))
def pc(aw): return progZ(aw).replace(GH,b2.F).replace("[G [#equalsData c]]","[G c]")
OUTc="[G %s %s %s]"%(b2.ex(Vn),OUTS,drop(FW))
add("C-nest",pc(b2.loop("(case [#equalsData c %s] zm)"%OUTc)))
add("C-seq",pc("(case [#equalsData c [G %s %s %s]] zm)"%(b2.ex(b2.loop(Vn)),OUTS,drop(FW))))
for n,r,s in out: print(n,r)
best={}
for n,r,s in out:
    k=n[0]
    if r and (k not in best or r<best[k][0]): best[k]=(r,s,n)
for k in best: open(H+{"A":"A2","C":"C4"}[k]+".src","w").write(best[k][1]+"\n"); print(k,best[k][2])
