"""open_rows.py: cps and given-k, the callers not finished before. Regions written for the arity of each protocol."""
import sys; from sjobs import *
A=defs(); L=[]; today={}
def mk(cid,site,reg,al,bl,co,lo,hi,base=snap5,tag=""):
    txt="(let (search %s open %s) (let (new %s) %s))"%(base.search,base.open,A[cid],base.expand(base.body,{site:reg})); sc=scope(txt)
    lv=[i for i,n in enumerate(sc) if n in al.split()]; L.append("%s@%s|%s|%s|%s|%s||%d|%d|8"%(cid,tag or site," ".join(T.tok(uplc.parse(txt)))," ".join(map(str,lv)),bl,co,lo,hi))
E="[#equalsData poster]"; EQ="[#equalsData r own]"
for c in ("given-k-test-raw.h","given-test-k-raw.h","given-test-raw-k.h","given-h.h"):
    # outputs: today 30 round three kept parts
    mk(c,"s2","[1001 (case [2000 [#unConstrData %s]] (\\ kt [new [2000 %s] [2000 %s]]))]"%(WC,T2("kt"),OUTS),"new","headList","u",26,58,tag="s2")
    for n,t in list(LIB3.items())+[("orig",snap5.expand("@o7@"))]:
        # inputs: today 36 round the test and [open second]
        mk(c,"o6","[1001 [[2000 %s] [new [2000 %s] ins]]]"%(SND,t),"new ins","headList","u",28,60,tag="s3B."+n)
c="cps.h"
mk(c,"s1","(case g [new [1001 (\\ h k [2000 %s])]])"%E,"poster","headList","u",24,80,tag="T1")
mk(c,"o6","[%s [new [open [1001 (\\ r res [2000 %s])]] ins]]"%(SND,EQ),"open","headList","u f",40,84,tag="T3-value-outside")
mk(c,"o6","[new [open [1001 (\\ r res [[2000 %s] [2000 %s]])]] ins]"%(SND,EQ),"open","headList","u f",40,92,tag="T3-value-inside")
open("j.op","w").write("\n".join(L)+"\n"); print(len(L)); print([l.split("|")[0] for l in L][-4:])
