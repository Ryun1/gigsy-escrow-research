"""batch.py FILE..: the largest number of refunds one transaction can hold before each program runs out of the chain's budget (reference first).
Also with 200 plain inputs beside the locks."""
import sys; sys.path[:0]=["lab/r2","lab"]; sys.setrecursionlimit(100000)
import engine, gen
from tx import *
from gen import DEADLINE
cfg=gen.load_config("round2"); ref_=gen.reference(cfg)
def big(i,ix): return C(0,B(bytes([i])*32),I(ix))
def tx(n,plain=0):
    locks=[Lock(big(5,k),100*ADA,cfg.datum(h28(1),DEADLINE),("refund",)) for k in range(n)]
    return Tx(cfg,locks,[(big(1,k),out("poster",2*ADA)) for k in range(max(1,plain))],[out("poster",100*n*ADA)],lo=DEADLINE+1).runs()
def most(p,plain=0):
    lo,hi=0,512
    while hi-lo>1:
        m=(lo+hi)//2
        if p.answer(tx(m,plain))==1: lo=m
        else: hi=m
    return lo
for p in [ref_]+[engine.Program(f) for f in sys.argv[1:]]:
    print(f"{p.name:28s} refunds in one transaction: {most(p)}, with 100 plain inputs before them: {most(p,100)}",flush=True)
