# place lov (and search, fst) at different lets
import sys,itertools; sys.path[:0]=['../../lab']
import uplc,cost,re
s=open(sys.argv[1]).read()
LOV="lov (\\ r [#lookupCoin $ $ [#unValueData [#headList r]]])"
assert LOV in s
b=s.replace(LOV+" ","")
best=[]
# candidate spots: every '(case ' or '[' start in main where lov's uses are inside
for m in re.finditer(r"[\(\[]",b):
    i=m.start(); d=0
    for j in range(i,len(b)):
        d+=b[j] in "([" ; d-=b[j] in ")]"
        if d==0: break
    e=b[i:j+1]
    if e.count("[lov ")!=b.count("[lov ") or e.startswith("(let ("): 
        if not e.startswith("(let ("): continue
    if e.startswith("(u ") : continue
    n=b[:i]+"(let ("+LOV+") "+e+")"+b[j+1:]
    try: t=uplc.parse(n); r=cost.score(t)
    except Exception: continue
    best.append((r["award"],r["bits"],n))
best.sort(key=lambda x:x[:2]); print([x[:2] for x in best[:6]]); open(sys.argv[2],"w").write(best[0][2])
