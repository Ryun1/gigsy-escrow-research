"""idr + Constr 0 [creator] built with the transaction-side empty list already bound after the datum (not the redeemer's leftover)."""
import sys,itertools; sys.path[:0]=['candidates/ram-find','candidates/auto','lab']
import hs,idr; from core import *
LD="[#equalsData creator (case [#unConstrData [fst w]] (\\ t (case t #headList #listData)))]"
S=suite(400,5)
best=None
for nil,(a,c) in dict(just=("(\\ creator dl _ _ ","(\\ creator dl nil _ "),opt=("(\\ creator dl _ _ ","(\\ creator dl _ nil "),purpose=("(\\ own opt _ ","(\\ own opt nil "),addr=("(\\ cred _ or _ t ","(\\ cred _ or nil t ")).items():
  for sig in ("last","ins"):
    b0=idr.base(sig); b0=hs.sub(b0,a,c); b0=hs.sub(b0,LD,"[#equalsData [#constrData tag [#mkCons creator nil]] [fst w]]")
    P=list(idr.orders(b0,idr.D)); rt=runtime(comp(named(uplc.parse(P[0])))); r=min((bitsof(named(uplc.parse(p))),i) for i,p in enumerate(P)); p=P[r[1]]; f=comp(named(uplc.parse(p)))
    print(nil,sig,r[0],round(rt,1),'award',round(award(r[0],rt),1),'diffs',sum(allowed(f,x)!=w for x,w in S),flush=True)
    if best is None or (award(r[0],rt),r[0])<best[0]: best=((award(r[0],rt),r[0]),p)
open('candidates/ram-find/idn-best.src','w').write(best[1]+"\n")
