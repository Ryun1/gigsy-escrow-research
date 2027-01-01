"""bud.py FILE.hex: the organiser's and ours on long and heavy transactions (cases of w-0d26ba/budget.py and attack.py, with our own file)"""
import sys; me=sys.argv[1]; sys.argv=["x"]; from pathlib import Path
exec(Path("candidates/c3/swap/w-0d26ba/attack.py").read_text().split("N=60000")[0])
mk=addrs[1]; P=bytes([1])*28; d=C(0,mk,B(P),B(b"token"),I(50)); good=C(0,mk,value(3,((P,b"token",50),)),UNIT0,NONE)
many=lambda k:value(9,tuple((bytes([7])*28,i.to_bytes(2,"big"),1) for i in range(k)))
pols=lambda k:value(9,tuple((i.to_bytes(2,"big")*14,b"",1) for i in range(k)))
o=lambda v:C(0,mk,v,UNIT0,NONE); both=(("organiser",ref_),("ours",engine.Program(me)))
for nr in (1,):
  for t,outs in (("three to others with 1240 tokens",[C(0,addrs[7],many(1240),UNIT0,NONE)]*3),("one good output",[]),("200 outputs of 1 token too little",[o(value(3,((P,b"token",49),)))]*200),("440 to others",[C(0,addrs[7],value(3),UNIT0,NONE)]*440),("three with 1240 tokens",[o(many(1240))]*3),("three with 145 policies",[o(pols(145))]*3)):
    c=ctx(C(1,ref(1),C(0,d)),I(0),d,outs+[good],nr)
    for n,p in both:
        r=engine.run(p.f,c); m,u=engine.units(r) if r is not None else (0,0); print(f"{nr} redeemer(s), {t:34} {n:10} mem {m/16.5e6:6.1%}  cpu {u/1e10:6.1%}", "" if r is not None else "refused",flush=True)
