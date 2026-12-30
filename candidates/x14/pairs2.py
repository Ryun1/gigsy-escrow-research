"""pairs2.py: a new `search` and a new `open` together. Only the inputs caller uses both, so only there can a pair gain more than the sum of its parts."""
from sjobs import *; from ojobs import OD
D=defs(); L=[]; BODY="(\\ r res (case [#equalsData r own] false (constr 1 res)))"; k=0
import mut
bt=lambda d:mut.bt(mut.of(d,["search","open"]))
SC="headList.h.tr miss-unit empty-unit knot-test K-headList.h.tr id.h.tr given-test-raw-k.h h.h.tr K-h.h.tr swap.h.tr k-h.h.tr headList.th.tr cps.h branch".split()
OC="ht drop-k ht-nest t0-ht kl-ht t-ht dbl fval drop f t-f flip only".split()
for c in SC:
    for q in OC:
        if c=="headList.h.tr" and q=="ht": pass
        body=snap5.expand(snap5.body,{"o6":"[1001 [open (\\ _ #headList) [new [open [2000 %s]] ins]]]"%BODY})
        txt="(let (search %s open %s) (let (new %s opn %s) %s))"%(S0,O0,D[c],OD[q],body); sc=scope(txt); lv=[i for i,n in enumerate(sc) if n in("new","opn","ins")]
        L.append("%s+%s@s3|%s|%s|%s|%s||%d|%d|8"%(c,q," ".join(T.tok(uplc.parse(txt)))," ".join(map(str,lv)),"headList dropList","u",37,69 if c=="headList.h.tr" and q=="ht" else 53))
open("j.pairs","w").write("\n".join(L)+"\n"); print(len(L),{c:bt(D[c])-185 for c in SC},{c:bt(OD[c])-79 for c in OC})
