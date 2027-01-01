"""budget.py: the organiser's and ours on big values and many outputs, against 16.5M mem and 10G cpu"""
import sys; sys.argv=["x"]; from pathlib import Path
exec(Path("candidates/c3/swap/w-0d26ba/attack.py").read_text().split("N=60000")[0])
mk=addrs[1]; P=bytes([1])*28; d=C(0,mk,B(P),B(b"token"),I(50)); good=C(0,mk,value(3,((P,b"token",50),)),UNIT0,NONE)
many=lambda k:value(9,tuple((bytes([7])*28,i.to_bytes(2,"big"),1) for i in range(k)))
pols=lambda k:value(9,tuple((i.to_bytes(2,"big")*14,b"",1) for i in range(k)))
o=lambda v:C(0,mk,v,UNIT0,NONE); both=[("organiser",ref_)]+[(n,engine.Program(f"candidates/c3/swap/w2-0d26ba/{n}.hex")) for n in ("g-hit","g-in","g-maker","back","deeper")]
for t,outs in (("100 tokens, one output",[o(many(100))]),("100 policies, one output",[o(pols(100))]),("200 outputs of 1 token",[o(value(3,((P,b"token",49),)))]*200),("1240 tokens (5,000 bytes)",[o(many(1240))]),("three of those (a full 16 kB)",[o(many(1240))]*3),("three of 145 policies",[o(pols(145))]*3)):
    c=ctx(C(1,ref(1),C(0,d)),I(0),d,outs+[good],1)
    for n,p in both:
        r=engine.run(p.f,c); m,u=engine.units(r) if r is not None else (0,0); print(f"{t:32} {n:10} mem {m/16.5e6:6.1%}  cpu {u/1e10:6.1%}", "" if r is not None else "FAILS",flush=True)
