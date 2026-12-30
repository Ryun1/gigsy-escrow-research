import sys; sys.path[:0]=['candidates/auto','lab','candidates/lead-b']
from mix import *
import uplc
R=[]
for sig in OPT['sig']:
  for out_ in OPT['out']:
    for first in("top","late"):
      o=dict(sig=sig,out=out_,chk="hash",first=first,val="top",ref="joint",opts="in" if sig=="fn-in" else "out",tail="err"); b=prog(o); B=None
      for g,s in lays(o,b):
        try:t=named(uplc.parse(s))
        except Exception: continue
        if closed(t) and (B is None or bitsof(t)<B[0]): B=(bitsof(t),s,t)
      rt=runtime(comp(B[2])); R.append((round(award(B[0],rt),1),B[0],round(rt,1),sig,out_,first,B[1]))
R.sort(); print(*[r[:6] for r in R[:4]],sep="\n"); open('candidates/lead-b/HASHONLY-mix.src','w').write(R[0][6]+"\n")
