"""small aimed test: python candidates/y9/mini.py FILE..   compares with the reference on hand-made transactions"""
import sys, itertools; sys.path.insert(0,'lab/r2')
import engine, gen
from tx import *
cfg=gen.load_config('round2'); REF=gen.reference(cfg); A=100*ADA
w,sc=addr('builder'),addr('other'); h=B(b"\x07"*32); good=cfg.datum(h28(1),DEADLINE); T=((b"\xab"*28,b"tok",5),)
W=[w,sc,addr('builder*'),addr('poster'),addr('contract'),C(0,scr(1),NONE),C(1,key(2),NONE),C(0,key(2)),C(0,C(0),NONE),C(0,C(0,h28(2),h28(1)),NONE),C(0,C(2,h28(2)),NONE),C(0),I(5),h28(2)]
R=[C(t,*f) for t in (0,1,2,3) for x in W for f in ([x],[x,h],[x,good],[x,C(0)],[h,x])]+[C(0),C(1),C(2),C(3),C(1,I(0)),L(),I(1)]
def o(a,**k): return out(a,A,**k)
O=[[o(w)],[o(w,datum=C(1,h))],[o(w,datum=C(2,good))],[o(w,script=C(0,h))],[o(sc)],[o(sc,datum=C(1,h)),o(sc,datum=C(2,good))],[o('poster'),o('contract')],[out('builder',A-1),o('builder')],[]]
S=[(1,),(2,1),(2,3,1),(2,),()]; LO=[None,DEADLINE-1,DEADLINE,DEADLINE+1]; D=[good,C(3,h28(1),I(DEADLINE),I(0)),C(0,h28(1)),C(0,h28(1),I(5)),C(0,h28(2),I(5)),C(0,h28(1),h),C(0),None]
oth=[[(ref_,out('poster',77*ADA)) for ref_ in r] for r in ([tx_ for tx_ in ()],[C(0,B(b"\x01"*32),I(0))],[C(0,B(b"\x09"*32),I(0))],[C(0,B(b"\x05"*32),I(1)),C(0,B(b"\x01"*32),I(0))])]
def txs():
    for r in R:
        for u in O:
            yield Tx(cfg,[Lock(5,A,good,('raw',r))],oth[1],u,(1,),DEADLINE+1)
            yield Tx(cfg,[Lock(5,A,good,('raw',r))],oth[2],u,(1,))
    for d,s,lo,t in itertools.product(D,S,LO,oth):
        for act,u in ((('award',w),O[0]),(('refund',),[])): yield Tx(cfg,[Lock(5,A,d,act)],t,u,s,lo)
    for n in (1,2,3):
        for act in (('award',w),('refund',)):
            for s in S: yield Tx(cfg,[Lock(5+i,A,good,act) for i in range(n)],oth[1],[o(w)]*n,s,DEADLINE+1)
    for tk in ((),T):
        for tk2 in ((),T): yield Tx(cfg,[Lock(5,A,good,('award',w),toks=tk)],oth[1],[out('builder',A,tk2)])
    for pay in (o('builder'),out('other',50*ADA,datum=C(2,good)),out('builder',50*ADA,datum=C(2,good))):   # look-alike inputs
        for b in (1,9): yield Tx(cfg,[Lock(5,A,good,('award',w))],[(ref(b),pay)],[out('builder',50*ADA),o(w)])
l=[t.runs() for t in txs()]; a=[REF.answer(r) for r in l]; print(len(l),'transactions,',a.count(1),'allowed')
for f in sys.argv[1:]:
    p=engine.Program(f); bad=[i for i,r in enumerate(l) if p.answer(r)!=a[i]]; print(f,'differences',len(bad))
    for i in bad[:2]: print(gen.describe(list(txs())[i]), 'reference', a[i])
