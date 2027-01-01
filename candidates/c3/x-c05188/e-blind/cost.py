"""cost.py FILE.src..: run cost and machine steps of the award and the refund the price is made of"""
import sys
sys.argv, files = sys.argv[:1], sys.argv[1:]
from bad import *
from collections import Counter
for fn in files:
    t=uplc.parse(open(fn).read()); f=engine.comp(t); out=[]
    class PP: term=t
    for g in G[:ns]:
        r=engine.run(f,O[g[1]])
        if r is None: out.append("fails"); continue
        m,c=r>>60,r&engine.MEM-1; out.append(f"{m*.0577+c*.0000721:.0f} ({engine.steps(PP,O[g[1]])} steps)")
    print(fn.split("/")[-1], uplc.bits(t), out)
