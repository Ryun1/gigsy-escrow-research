"""aimed at the shared descent: redeemers that try to reach the refund's branch or borrow the validity range; also runs that aren't spends"""
import sys; sys.path.insert(0,'lab/r2')
import engine, gen
from tx import *
cfg=gen.load_config('round2'); REF=gen.reference(cfg); A=100*ADA; H=I(2**60); w=addr('builder'); good=cfg.datum(h28(1),DEADLINE); own=C(0,h28(1),I(5))
V=[rng(lo,hi) for lo in (None,DEADLINE,DEADLINE+1) for hi in (None,DEADLINE+9)]
X=[H,C(0,H),C(1,H),C(0,C(0,H)),C(0,C(1,H)),C(1,C(1,H)),C(0,C(1,H),NONE),C(0,C(1,H),C(1)),C(0,C(2,H)),C(0,C(1)),C(0,C(0)),C(0,C(1,h28(2))),C(0),C(1),w,addr('poster'),addr('contract'),*V,*[v.v[1][0] for v in V]]
R=[C(t,*f) for t in (0,1,2,5) for x in X for f in ([x],[x,C(0)],[x,x],[C(0),x])]+[C(t) for t in range(5)]+X
def txs():
    for r in R:
        for u in ([],[out('builder',A)]):
            for lo in (None,DEADLINE,DEADLINE+1):
                for d in (good,own) if lo else (good,): yield Tx(cfg,[Lock(5,A,d,('raw',r))],[(ref(1),out('poster',77*ADA))],u,(1,),lo)
    for p in (C(0,h28(OWN)),C(2,scr(OWN)),C(3,I(0),C(0,scr(OWN),NONE)),C(3,I(0),C(0,key(1),NONE)),C(4,C(0,scr(OWN))),C(5,I(0),C(0,I(1),w))):
        for r in (C(1),C(0,w)):
            for s in ((1,),(OWN,),(1,OWN)):
                yield Tx(cfg,[],[(ref(1),out('poster',77*ADA))],[out('builder',A)],s,DEADLINE+1,also=[(p,p,r)])
                yield Tx(cfg,[Lock(5,A,good,('award',w))],[(ref(1),out('poster',77*ADA))],[out('builder',A)],s,DEADLINE+1,also=[(p,p,r)])
l=[t.runs() for t in txs()]; a=[REF.answer(r) for r in l]; print(len(l),'transactions,',a.count(1),'allowed')
for f in sys.argv[1:]:
    p=engine.Program(f); bad=[i for i,r in enumerate(l) if p.answer(r)!=a[i]]; print(f,'differences',len(bad))
    for i in bad[:2]: print(gen.describe(list(txs())[i]), 'reference', a[i])
