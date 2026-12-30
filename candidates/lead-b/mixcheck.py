import sys,itertools; sys.path[:0]=['candidates/auto','lab','candidates/lead-b']
import mix; from mix import *
base=dict(sig="fn",out="fn",chk="ld",first="late",val="top",ref="joint",opts="out",tail="err")
def best(o):
    b=prog(o)
    if b is None: return None
    B=None
    for g,s in lays(o,b):
        try:t=named(uplc.parse(s))
        except Exception: continue
        if closed(t):
            n=bitsof(t)
            if B is None or n<B[0]: B=(n,s,t)
    rt=runtime(comp(B[2])); return round(award(B[0],rt),1),B[0],round(rt,1),B[1]
print("base",best(base)[:3])
for k,vs in OPT.items():
    for v in vs:
        if v!=base[k]:
            o={**base,k:v}; r=best(o); print(k,v,r and r[:3])
