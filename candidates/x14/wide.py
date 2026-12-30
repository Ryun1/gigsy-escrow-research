"""wide.py: step 2, the open rows with wider regions. Outputs = the call plus getting the key hash from the credential pair. Inputs = the call plus the way to the value, as holes at each end of it: the test's answer (A), everything round the test (B), and for the award-inside form (e.src) the call and the value's place."""
import sys; from sjobs import *
D=defs(); L=[]; E="[#equalsData poster]"; EQ="[#equalsData r own]"
def mk(cid,tag,txt,al,bl,co,lo,hi):
    sc=scope(txt); lv=[i for i,n in enumerate(sc) if n in al.split()]
    L.append("%s@%s|%s|%s|%s|%s||%d|%d|8"%(cid,tag," ".join(T.tok(uplc.parse(txt)))," ".join(map(str,lv)),bl,co,lo,hi))
def P(cid,over): return "(let (search %s open %s) (let (new %s) %s))"%(S0,O0,D[cid],snap5.expand(snap5.body,over))
GK={"given-k-test-raw.h":"[new K T R]","given-test-k-raw.h":"[new T K R]","given-test-raw-k.h":"[new T R K]"}
OUTB="headList tailList dropList chooseList"
for c in list(GK)+["given-h.h","id.h.tr","headList.h.tr"]:
    mk(c,"out",P(c,{"s2":"[1001 (case [2000 [#unConstrData %s]] (\\ kt [new [2000 %s] [2000 %s]]))]"%(WC,T2("kt"),OUTS)}),"new",OUTB,"u",22,58)
    for n,t in list(LIB3.items())+[("orig",snap5.expand("@o7@"))]:
        mk(c,"inB."+n,P(c,{"o6":"[1001 [[2000 %s] [new [2000 %s] ins]]]"%(SND,t)}),"new ins open","headList tailList dropList chooseList","u",20,60)
def call(c,t):
    g={**GK,"given-h.h":"[new K T R]","id.h.tr":"[#headList [new T R]]","headList.h.tr":"[new T R]"}[c]
    return g
for c in list(GK)+["given-h.h","id.h.tr","headList.h.tr"]:
    for kn,k in (("headList","#headList"),("id","(\\ z z)"),("second",SND)):
        if c in("id.h.tr","headList.h.tr") and kn!="headList": continue
        for wn,w in (("snd","[%s %%s]"%SND),("none","%s"),("head","[#headList %s]")):
            t="[open (\\ r res (case %s false [1001 unit]))]"%EQ; x=call(c,t).replace("K",k).replace("T",t).replace("R","ins")
            mk(c,"inA.%s.%s"%(kn,wn),P(c,{"o6":w%x}),"open r res","headList tailList dropList unConstrData chooseList","u f",8,48)
c="cps.h"
mk(c,"T1",P(c,{"s1":"(case g [new [1001 (\\ h k [2000 %s])]])"%E}),"poster","headList","u",24,76)
mk(c,"out",P(c,{"s2":"[1001 (case [2000 [#unConstrData %s]] (\\ kt [new [2000 %s] [2000 %s]]))]"%(WC,T2("kt"),OUTS)}),"new",OUTB,"u",22,58)
mk(c,"in-test",P(c,{"o6":"[new [open [1001 (\\ r res [2000 %s])]] ins]"%EQ}),"open","headList","u f",24,72)
mk(c,"in-test-snd",P(c,{"o6":"[%s [new [open [1001 (\\ r res [2000 %s])]] ins]]"%(SND,EQ)}),"open","headList","u f",24,72)
mk(c,"in-test-snd-kept",P(c,{"o6":"[new [open [1001 (\\ r res [[2000 %s] [2000 %s]])]] ins]"%(SND,EQ)}),"open","headList","u f",24,72)
open("j.wide","w").write("\n".join(L)+"\n"); print(len(L))
# award-inside form: e.src, whose F is given-test-raw-k. old F and new F are the same helper there.
src=(R0/"candidates/w23/e.src").read_text(); L.clear(); src=re.sub(r"\s+"," ",src)
val="[U (\\ _ #headList) [#headList is]]"; assert src.count(val)==1
i=src.index("[F [U (\\ x is"); d=0
for j in range(i,len(src)):
    d+=src[j] in "[("; d-=src[j] in "])"
    if d==0: break
cal=src[i:j+1]; m=re.fullmatch(r"\[F \[U \(\\ x is \(case (\[#equalsData ref x\]) false (.*)\)\)\] inputs\]",cal); inner=m[2]
mk("e","value",src.replace(val,"[1001 %s]"%val),"U is","headList tailList dropList unConstrData","u",8,72)
mk("e","call",src.replace(cal,"[1001 [F [2000 [U (\\ x is (case %s false %s))]] inputs]]"%(m[1],inner)),"F inputs","headList tailList chooseList","u",8,60)
mk("e","call+test",src.replace(cal,"[1001 [F [U (\\ x is (case [2000 %s] false [2000 %s]))] inputs]]"%(m[1],inner)),"F U inputs","headList","u f",30,84)
open("j.e","w").write("\n".join(L)+"\n"); open("e.tok","w").write(" ".join(T.tok(uplc.parse(src)))); print(len(L))
