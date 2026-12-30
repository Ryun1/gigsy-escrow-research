"""traps.py F..: redeemer pieces standing in for NoDatum. Every tag 0..3, extra = hash / datum / none / two, key or script winner, output datum none / hash / inline."""
import sys; sys.path[:0]=["lab/r2","lab"]
import engine, gen
from tx import *
cfg=gen.load_config("round2"); ref=gen.reference(cfg); P=[engine.Program(f) for f in sys.argv[1:]]; bad=[0]*len(P); n=ok=0
h=B(b"\x07"*32); d=C(0,h28(1),I(5))
winners=[addr("other"),addr("builder"),addr("poster")]
for w in winners:
  for tag in range(4):
    for ex in ([],[h],[d],[h,d],[C(1)],[C(0)]):
      for od in (C(0),C(1,h),C(2,d)):
        for scr_ in (NONE,C(0,h28(7))):
          for lo in (None,DEADLINE+1):
            t=Tx(cfg,[Lock(5,datum=C(0,h28(1),I(DEADLINE)),act=("raw",C(tag,w,*ex)))],outs=[out(w,100*ADA,datum=od,script=scr_)],lo=lo)
            r=t.runs(); a=bool(ref.answer(r)); n+=1; ok+=a
            for i,p in enumerate(P):
              if bool(p.answer(r))!=a: bad[i]+=1
print(n,"transactions,",ok,"allowed")
for f,b in zip(sys.argv[1:],bad): print(f,"differences",b)
