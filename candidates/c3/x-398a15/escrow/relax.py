#!/usr/bin/env python3
"""relax.py   (WITHOUT="K" etc. in the environment) the least smooth cost if some proofs weren't needed, against early-w's 6,316.1. Stops after about a minute with a lower bound."""
import glue4 as g,time,os
g.NAMED=g.FIRST=False; g.WHERE="after"; S=g.AFTER; b=float(os.environ.get("FROM","6190")); t=time.time()
while True:
    v=g.solve(S,b)
    if v<=b or time.time()-t>45: break
    b+=25
if v<=b:
    c,p=next(g.plans(S,v+.01)); import uplc; s=g.program(p); print("without",os.environ.get("WITHOUT"),"least",round(v,1),"=",round(v-6316.14,1),"bits",uplc.bits(uplc.parse(s)),"|",p[-900:] if os.environ.get("SHOW") else "")
else: print("without",os.environ.get("WITHOUT"),"over",b,"= over",round(b-6316.14,1))
