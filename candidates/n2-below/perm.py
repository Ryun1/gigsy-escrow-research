import sys,re,itertools
sys.path[:0]=["../../lab","../auto"]
import uplc,cost
s=open('../orch/final-f.src').read()
O='(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))'; V='(\\ v _ [#lookupCoin $ $ [#unValueData v]])'; F='[open (\\ a _ a)]'; W='(\\ f raw (case [#unListData raw] [f f]))'; S='(\\ g [walk (\\ s h t (case [g h] (case t [s s]) (\\ _ unit)))])'
D=dict(open=O,value=V,first=F,walk=W,search=S); a=s.index('[open [open (\\ ins'); b=s.index('(\\ g [walk'); core=s[a:b].rstrip(); core=core[:-1].rstrip()
r=[]
for p in itertools.permutations(D):
    if p.index('open')>p.index('first') or p.index('walk')>p.index('search'): continue
    t=core
    for n in reversed(p): t=f'[(\\ {n} {t}) {D[n]}]'
    u=uplc.parse(t); c=cost.score(u); r.append((c['award'],c['bits'],c['steps'],p,t))
r.sort(key=lambda x:x[:2]); print(len(r)); [print(x[:4]) for x in r[:4]+r[-2:]]
open('perm.src','w').write(r[0][4]+"\n")
