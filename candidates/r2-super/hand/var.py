import sys; sys.path[:0]=['../../lab','.']
import uplc,cost
from pads import pads
def sc(n,s):
    try: t=uplc.parse(s); r=cost.score(t); print(n,r["award"],r["bits"],round(r["steps"],1) if "steps" in r else "",pads(t) if False else ""); open(f"hand/{n}.src","w").write(s)
    except Exception as e: print(n,"ERR",type(e).__name__,str(e)[:80])
def rep(s,*ps):
    for a,b in ps: assert s.count(a)>=1,a; s=s.replace(a,b)
    return s
