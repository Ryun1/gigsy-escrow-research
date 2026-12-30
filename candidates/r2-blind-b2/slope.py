"""slope.py FILE..: mem and cpu of one award and one refund as signers, inputs or outputs grow, beside the reference"""
import sys
sys.path[:0]=['lab/r2','lab']
import engine, gen
from tx import *
cfg=gen.load_config('round2')
ps=[('reference',gen.reference(cfg))]+[(f.split('/')[-1],engine.Program(f)) for f in sys.argv[1:]]
d=cfg.datum(h28(1),DEADLINE); M_=1<<60
def fund(n): return [(ref(5+i),out('poster',5*ADA)) for i in range(n)]
def go(act,ns,ni,no,lo=None):
    l=Lock(200,datum=d,act=act)
    sg=[200-i for i in range(ns-1)]+[1]
    outs=[out('thief',2*ADA) for _ in range(no-1)]+[out('builder',100*ADA)]
    return Tx(cfg,[l],fund(ni),outs,signers=sg,lo=lo).runs()[0]
for act,lo in ((('award',addr('builder')),None),(('refund',),DEADLINE+60000)):
    for what,a in (('base',(1,1,1)),('+20 signers',(21,1,1)),('+20 inputs',(1,21,1)),('+20 outputs',(1,1,21))):
        c=go(act,*a,lo=lo); r=[]
        for n,p in ps:
            x=engine.run(p.f,c); r.append(f"{n}: "+("FAIL" if x is None else f"mem {x>>60} cpu {x&M_-1}"))
        print(act[0],what,' | '.join(r))
