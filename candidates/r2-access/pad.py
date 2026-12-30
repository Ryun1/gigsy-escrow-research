"""For each genx variant: bits if the first empty bytestring padded ideally (1 bit), and the price that would give."""
import sys, itertools; sys.path.insert(0,"candidates/r2-access"); import genx; from genx import *
def minbits(t):
    # shift the start 0..7 and see how much smaller the program body gets
    b=[uplc.bits(t,24+k)-k for k in range(8)]; return min(b)
def f(o):
    p=next(iter(genx.orders(o))); s=build(o,p); t=uplc.parse(s)
    try: r=cost.score(t)
    except Exception: return None
    m=minbits(t); ex=r["mem"]*.0577+r["cpu"]*.0000721
    return (m//8+3)*44+ex, m, round(r["steps"],1), {k:v for k,v in o.items() if v not in(0,"purpose","true")}
if __name__=="__main__":
    V=[]
    for vs in itertools.product(*OPT.values()):
        o=dict(zip(OPT,vs))
        if o["ck"] in(1,2,3) or o["miss"]==1 or o["sigc"]=="nil" or o["refp"]!="purpose" or o["adain"]: continue
        V.append(o)
    print(len(V)); R=[r for r in map(f,V) if r]; R.sort(key=lambda r:r[0])
    for r in R[:25]: print(round(r[0],1),*r[1:])
