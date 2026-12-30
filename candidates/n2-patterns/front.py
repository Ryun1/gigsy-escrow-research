import sys,itertools; sys.path[:0]=["../../lab"]; import uplc,cost,gen3
O={**gen3.OPT,"ada":(1,2),"order":("ofg",),"fpos":(0,)}; R=[]
for c in itertools.product(*O.values()):
    o=dict(zip(O,c)); s=gen3.prog(o)
    if not s: continue
    r=cost.score(uplc.parse(s)); rt=r["mem"]*.0577+r["cpu"]*.0000721; R.append((r["bits"],round(rt),r["award"],{k:v for k,v in o.items()}))
R.sort(key=lambda x:x[:2]); m=9e9
for x in R:
    if x[1]<m: m=x[1]; print(*x)
print("best"); [print(*x) for x in sorted(R,key=lambda x:5.5*x[0]+x[1])[:6]]
