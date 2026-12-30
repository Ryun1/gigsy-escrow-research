"""long.py FILE..: largest number of outputs / inputs a program can stand, payment (or lock) first or last. A 16 KB transaction holds at most about 440 outputs or 430 inputs."""
import sys; sys.path[:0]=["lab/r2","lab"]; sys.setrecursionlimit(200000)
import engine, gen
from tx import *
from tx import ref as R
cfg=gen.load_config("round2"); w=addr("builder"); ref=gen.reference(cfg)
def tx(no,ni,first):
    pay=out(w,100*ADA); ot=[out("thief*",ADA+i) for i in range(no)]
    oth=[(C(0,B((i+(300 if first else 0)).to_bytes(2,"big")*16),I(0)),out("thief*",ADA+i)) for i in range(1,ni+1)]
    return Tx(cfg,[Lock(C(0,B((1 if first else 60000).to_bytes(2,"big")*16),I(0)),datum=C(0,h28(1),I(DEADLINE)),act=("award",w))],others=oth,outs=[pay]+ot if first else ot+[pay]).runs()
ps=[("reference",ref)]+[(f.split("/")[-1],engine.Program(f)) for f in sys.argv[1:]]
for n,p in ps:
    r=[]
    for lab,f in (("outs, payment first",lambda k:tx(k,1,True)),("outs, payment last",lambda k:tx(k,1,False)),("ins, lock first",lambda k:tx(1,k,True)),("ins, lock last",lambda k:tx(1,k,False))):
        lo,hi=0,2000
        while hi-lo>10:
            m=(lo+hi)//2
            if p.answer(f(m))==1: lo=m
            else: hi=m
        r.append(f"{lab}: {lo}")
    print(n,"|"," | ".join(r),flush=True)
