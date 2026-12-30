"""collect.py OUT WINDOW: every program in candidates/ that prices within WINDOW of the best, as search seeds (the Rust side rejects unsafe ones)"""
import sys,glob,os,time
from pathlib import Path
R0=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R0/"lab"),str(R0/"candidates/auto")]
import core,cost,uplc
import tok as TK; tok=TK.tok
import fuzz
from ctx import *
own,A,d=ref(5),100*ADA,datum(); PRE=[]
for sc,h,want in ((1,1,True),(0,1,False),(0,2,True)):
    a=C(0,C(sc,h28(h)),C(1)); PRE.append((context([(own,out("contract",A,d)),(ref(9),out("poster",A))],[C(0,a,value(A),C(0),C(1))],["poster"],C(0,a),own,d),want))
L=[]; seen=set()
for p in glob.glob(str(R0/"candidates/**/*.src"),recursive=True):
    try:
        if "/r2-super/found/" in p: continue
        t=uplc.parse(open(p).read())
        if not all(fuzz.ok(t,c)==w for c,w in PRE): continue
        r=cost.score(t); n=core.named(t); TK.core_names.clear(); TK.names(t); s_=' '.join(tok(n)); k=hash(core.key(n))
    except Exception: continue
    if k in seen: continue
    seen.add(k); L.append((5.5*r["bits"]+r["mem"]*.0577+r["cpu"]*.0000721,p,s_))
L.sort(key=lambda x:x[0]); q={}
for x in L: q.setdefault((round(x[0],1),x[1].split("/")[-2]),x)
L=sorted(q.values(),key=lambda x:x[0]); w=float(sys.argv[2]); lo=float(sys.argv[4]); L=[x for x in L if lo<=x[0]<lo+w][:int(sys.argv[3])]
open(sys.argv[1],"w").write("".join(n+"\n" for _,_,n in L))
for s,p,_ in L[:25]: print(f"{s:.1f}",p.split("candidates/")[1])
print(len(L),"seeds")
