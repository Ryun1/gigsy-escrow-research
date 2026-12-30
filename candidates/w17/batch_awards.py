"""batch_awards.py FILE..: how many awards one transaction can hold before the chain's budget runs out (reference first); plain inputs, outputs or signers in front as a second axis"""
import sys; sys.path[:0]=["lab/r2","lab"]; sys.setrecursionlimit(100000)
import engine, gen
from tx import *
from gen import DEADLINE
cfg=gen.load_config("round2"); ref_=gen.reference(cfg)
def big(i,ix): return C(0,B(bytes([i])*32),I(ix))
def tx(n,ins=0,outs=0,rev=False,same=False):
    amt=lambda k:(100 if same else 100+k)*ADA
    locks=[Lock(big(5,k),amt(k),cfg.datum(h28(1),DEADLINE),("award",addr("builder"))) for k in range(n)]
    pay=[out("builder",amt(k)) for k in range(n)]
    return Tx(cfg,locks,[(big(1,k),out("poster",2*ADA)) for k in range(max(1,ins))],[out("poster",3*ADA)]*outs+(pay[::-1] if rev else pay)).runs()
def most(p,**a):
    lo,hi=0,400
    while hi-lo>1:
        m=(lo+hi)//2
        if p.answer(tx(m,**a))==1: lo=m
        else: hi=m
    return lo
S={"plain":{}, "outputs reversed":dict(rev=True), "one shared payment":dict(same=True), "60 inputs first":dict(ins=60), "60 outputs first":dict(outs=60)}
for p in [ref_]+[engine.Program(f) for f in sys.argv[1:]]: print(f"{p.name:26s}", {k:most(p,**v) for k,v in S.items()}, flush=True)
