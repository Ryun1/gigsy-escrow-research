"""the dearest value the ledger allows (5,000 bytes, one policy, 2-byte names, small amounts), in outputs to the maker, as many as 16 kB holds"""
import sys; sys.argv=["x"]; from pathlib import Path
exec(Path("candidates/c3/swap/w-0d26ba/attack.py").read_text().split("N=60000")[0])
mk=addrs[1]; P=bytes([1])*28; d=C(0,mk,B(P),B(b"token"),I(50))
v=value(9,tuple((bytes([7])*28,i.to_bytes(2,"big"),1) for i in range(1240)))
for k in (1,3):
    c=ctx(C(1,ref(1),C(0,d)),I(0),d,[C(0,mk,v,UNIT0,NONE)]*k+[C(0,mk,value(3,((P,b"token",50),)),UNIT0,NONE)],1)
    for n,p in (("reference",ref_),("ours",engine.Program("candidates/c3/swap/w-0d26ba/swap-6321.hex"))): print(k,n,"mem %d cpu %d"%engine.units(engine.run(p.f,c)))
