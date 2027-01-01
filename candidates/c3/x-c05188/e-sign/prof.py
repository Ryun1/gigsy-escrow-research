"""Steps and builtins of a program on the scored transactions; prof.py FILE [names of parts to compare]"""
import sys, json
sys.path[:0]=["/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions","/Users/xxxx/auto-research/gigsy-escrow-research/lab"]
import price as P, uplc
C=[]
def tup(d):
    k,v=d.k,d.v
    if k in "IB": return (k,v)
    if k=="C": return (k,(v[0],[tup(x) for x in v[1]]))
    if k=="L": return (k,[tup(x) for x in v])
    return (k,[(tup(a),tup(b)) for a,b in v])
runs=P.scored("escrow")
for f in sys.argv[1:]:
    src="\n".join(l for l in open(f).read().split("\n") if not l.startswith("#")) 
    b,r,p,_=P.price(src,runs); print(f, "bits",b,"run %.2f price %.2f"%(r,p))
    for i,rr in enumerate(runs):
        for c in rr:
            pr={}; v,m,cpu,st=uplc.evaluate(uplc.parse(src),tup(c),pr); print(["award","refund"][i],v,"steps",st,"run %.2f"%(m*.0577+cpu*.0000721)); print("  ",{k:round(x,2) for k,x in pr.items()})
