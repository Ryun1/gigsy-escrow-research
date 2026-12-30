"""c10b.py: the open rows and the best rows again on c10, all three callers"""
from sjobs import *
D=defs(); L=[]; E="[#equalsData poster]"
def mk(cid,tag,over,al,bl,co,lo,hi):
    txt="(let (search %s open %s) (let (new %s) %s))"%(S0,O0,D[cid],c10.expand(c10.body,over)); sc=scope(txt); lv=[i for i,n in enumerate(sc) if n in al.split()]
    L.append("%s@%s|%s|%s|%s|%s||%d|%d|8"%(cid,tag," ".join(T.tok(uplc.parse(txt)))," ".join(map(str,lv)),bl,co,lo,hi))
for c in "headList.h.tr miss-unit empty-unit knot-test K-headList.h.tr id.h.tr given-k-test-raw.h given-test-k-raw.h given-test-raw-k.h given-h.h cps.h".split():
    mk(c,"s1",{"s1":"[1001 (case g [new [2000 %s]])]"%E},"new open g poster","headList tailList unMapData unListData chooseList","u f",26,58)
    mk(c,"s2",{"s2":"[1001 [[new [2000 %s] [2000 %s]] (case [2000 [#unConstrData %s]] #dropList)]]"%(T2("tag"),OUTS,WC)},"new","headList tailList chooseList dropList","u",17,49)
    mk(c,"in",{"o6":"[1001 [[2000 %s] [new [2000 %s] ins]]]"%(SND,snap5.expand("@o7@"))},"new ins","headList dropList","u",28,60)
open("j.c10b","w").write("\n".join(L)+"\n"); print(len(L))
