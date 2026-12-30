"""batch_award.py FILE..: how large each part of an award (and of a refund) can grow before a program runs out of the chain's budget, against the reference.
Wanted: every column at least the reference's, or at the search limit. The biggest sizes are far past what fits in a transaction (16 KB); that only makes the check stricter."""
import sys; sys.path[:0]=["lab/r2","lab"]; sys.setrecursionlimit(1000000)
import engine, gen
from tx import *
from gen import DEADLINE
cfg=gen.load_config("round2"); ref_=gen.reference(cfg); TOP=1024
def big(i,ix): return C(0,B(bytes([i])*32),I(ix))
def lock(i,ix=0,act=("award",addr("builder")),toks=()): return Lock(big(i,ix),100*ADA,cfg.datum(h28(1),DEADLINE),act,toks=toks)
pay=lambda n=1: out("builder",100*n*ADA)
own=lambda: (big(9,0),out("poster",77*ADA))
toks=lambda n: [(bytes([7])*28,k.to_bytes(4,"big"),1) for k in range(n)]
def T(locks,others=(),outs=(),**k): return Tx(cfg,locks,list(others),list(outs),**k).runs()
CASES={
 "award: inputs before the lock": lambda n: T([lock(5)],[(big(1,k),out("poster",2*ADA)) for k in range(n)]+[own()],[pay()]),
 "award: inputs after the lock":  lambda n: T([lock(5)],[(big(8,k),out("poster",2*ADA)) for k in range(n)]+[own()],[pay()]),
 "award: outputs before the pay": lambda n: T([lock(5)],[own()],[out("poster",2*ADA) for _ in range(n)]+[pay()]),
 "award: outputs to winner first":lambda n: T([lock(5)],[own()],[out("builder",2*ADA) for _ in range(n)]+[pay()]),
 "award: outputs after the pay":  lambda n: T([lock(5)],[own()],[pay()]+[out("poster",2*ADA) for _ in range(n)]),
 "award: tokens in the lock":     lambda n: T([lock(5,toks=toks(n))],[own()],[out("builder",100*ADA,toks(n))]),
 "award: signers before poster":  lambda n: T([lock(5)],[own()],[pay()],signers=tuple([200]*n+[1])),
 "refund: signers before poster": lambda n: T([lock(5,act=("refund",))],[own()],[out("poster",100*ADA)],lo=DEADLINE+1,signers=tuple([200]*n+[1])),
 "refund: tokens in the lock":    lambda n: T([lock(5,act=("refund",),toks=toks(n))],[own()],[out("poster",100*ADA,toks(n))],lo=DEADLINE+1),
 "awards in one transaction":     lambda n: T([Lock(big(5,k),(100+k)*ADA,cfg.datum(h28(1),DEADLINE),("award",addr("builder"))) for k in range(max(n,1))],[own()],[out("builder",(100+k)*ADA) for k in range(max(n,1))]),
}
def most(p,f):
    if p.answer(f(0))!=1: return "refused at 0"
    lo,hi=0,TOP
    while hi-lo>1:
        m=(lo+hi)//2
        if p.answer(f(m))==1: lo=m
        else: hi=m
    return lo
ps=[ref_]+[engine.Program(f) for f in sys.argv[1:]]
print(f"{'':34s}"+" ".join(f"{p.name[:18]:>18s}" for p in ps))
for n,f in CASES.items():
    r=[most(p,f) for p in ps]; bad=[x for x in r[1:] if isinstance(x,str) or isinstance(r[0],int) and x<r[0]]
    print(f"{n:34s}"+" ".join(f"{x!s:>18s}" for x in r)+("   WORSE THAN THE REFERENCE" if bad else ""),flush=True)
