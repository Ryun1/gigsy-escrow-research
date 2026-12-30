import sys; sys.path[:0]=['candidates/auto','lab','candidates/lead-b']
from mix import *
import uplc
R=[]
for sig in OPT['sig']:
  for out_ in OPT['out']:
    for first in("top","late"):
      for ref_ in("joint","split"):
        o=dict(sig=sig,out=out_,chk="build",first=first,val="top",ref=ref_,opts="in" if sig=="fn-in" else "out",tail="free"); b=prog(o)
        b=b.replace("[#mkCons poster rest]","[#mkCons poster end]").replace("(\\ own opt _ ","(\\ own opt end ")
        c=b.index("(case [#equalsData [#constrData"); d=0
        for i in range(c,len(b)):
            d+=b[i] in"(["; d-=b[i] in")]"
            if d==0: break
        b=b[:c]+"(case rest error "+b[c:i+1]+")"+b[i+1:]; B=None
        for g,s in lays(o,b):
            try:t=named(uplc.parse(s))
            except Exception: continue
            if closed(t) and (B is None or bitsof(t)<B[0]): B=(bitsof(t),s,t)
        if not B: continue
        rt=runtime(comp(B[2]))
        if rt: R.append((round(award(B[0],rt),1),B[0],round(rt,1),sig,out_,first,ref_,B[1]))
R.sort(); print(*[r[:7] for r in R[:5]],sep="\n"); open('candidates/lead-b/m4-best.src','w').write(R[0][7]+"\n")
