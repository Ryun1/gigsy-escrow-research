"""steps and builtins of a program on the two scored transactions, award then refund"""
import sys; R="/Users/xxxx/auto-research/gigsy-escrow-research/"; sys.path[:0]=[R+"candidates/c3/x-c05188/fractions",R+"lab"]
import price, uplc
from engine import uncbor
def raw(d):
    k,v=d.k,d.v
    if k=="C": return (k,(v[0],[raw(a) for a in v[1]]))
    if k=="L": return (k,[raw(a) for a in v])
    if k=="M": return (k,[(raw(a),raw(b)) for a,b in v])
    return (k,v)
t=uplc.parse(open(sys.argv[1]).read())
for r in price.scored("escrow"):
    for c in r:
        p={}; v,m,u,s=uplc.evaluate(t,raw(c),p); print(s,"steps",round(m*.0577+u*.0000721,1),{k:round(x,1) for k,x in p.items()})
