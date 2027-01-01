"""prof.py FILE.src..  steps and builtin runs of the scored transactions, by kind (hand-design helper)"""
import sys, json
sys.path[:0]=["/Users/xxxx/auto-research/gigsy-escrow-research/lab/r2","/Users/xxxx/auto-research/gigsy-escrow-research/lab"]
import uplc, engine
from engine import uncbor
d=json.load(open("/Users/xxxx/auto-research/gigsy-escrow-research/lab/c3/work/counter.json"))
rows=[r for r in d["rows"] if r["scored"]]
def tup(x):
    k,v=x.k,x.v
    if k in "IB": return (k,v)
    if k=="C": return (k,(v[0],[tup(y) for y in v[1]]))
    if k=="L": return (k,[tup(y) for y in v])
    return (k,[(tup(a),tup(b)) for a,b in v])
C=[tup(uncbor(bytes.fromhex(r["runs"][0]))) for r in rows]
if __name__=="__main__":
  for f in sys.argv[1:]:
    if f=="ctx":
        for r in rows: print(uncbor(bytes.fromhex(r["runs"][0])))
        continue
    t=uplc.parse("\n".join(l for l in open(f) if l[0]!="#")); b=uplc.bits(t)
    for c in C:
        p={}; v,m,cpu,s=uplc.evaluate(t,c,p)
        rt=m*.0577+cpu*.0000721; st=s*(5.77+1.1536)
        print(f"{f}: {b} bits, {s} steps = {st:.0f}, builtins {rt-st:.0f}, run {rt:.0f}, total {uplc.size(t)*44+rt:.0f}", v)
    print({k:round(x) for k,x in p.items()})
