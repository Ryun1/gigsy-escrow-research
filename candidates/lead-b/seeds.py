"""Seeds for the superoptimiser: the best let order for each distinct option set of zero.py, kept only if correct on the quick suite."""
import sys; sys.path[:0]=['candidates/lead-b','candidates/auto','lab','candidates/r2-super']
import zero, itertools, core, cost, uplc
import tok as TK
from core import *
R=[r for r in map(zero.do,itertools.product(*zero.OPT.values())) if r and r[0]!="FAIL"]
g={}
for r in R:
    k=tuple(sorted((a,b) for a,b in r[3].items() if a not in("adapos","findpos","fall","swap","zero")))
    s=5.5*r[1]+r[2]
    if k not in g or s<g[k][0]: g[k]=(s,r)
L=sorted(g.values(),key=lambda x:x[0])[:24]; S=suite(300,9); out_=[]
for s,r in L:
    t=uplc.parse(r[5]); f=comp(named(t))
    if any(allowed(f,c)!=w for c,w in S): continue
    TK.core_names.clear(); TK.names(t); out_.append(" ".join(TK.tok(core.named(t)))); print(f"{s:.1f}",*r[:4])
open('candidates/lead-b/so/seeds.tok','w').write("\n".join(out_)+"\n"); print(len(out_),"seeds")
