"""eqcost.py FILE: every equalsData call on the priced awards, with its size and price."""
import sys; sys.path[:0]=["lab/r2","lab"]
import collections, engine, gen, price, uplc, tx
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg)
def sz(d):
    k,v=d.k,d.v
    if k=="I": return 4+max(1,(v.bit_length()-1)//64+1 if v else 1)
    if k=="B": return 4+max(1,(len(v)-1)//8+1)
    if k=="C": return 4+sum(map(sz,v[1]))
    if k=="L": return 4+sum(map(sz,v))
    return 4+sum(sz(a)+sz(b) for a,b in v)
def kind(d):
    if d.k=="B": return "key"
    if d.k=="C" and len(d.v[1])==4: return "output"
    if d.k=="C" and len(d.v[1])==2: return "ref"
    return d.k+"?"
tot=collections.Counter(); cost=collections.Counter(); hit=collections.Counter()
orig=uplc.run_builtin; cur=None
def wrap(n,a):
    r=orig(n,a); c=r[1]*.0000721+r[2]*.0577
    key=n if n!="equalsData" else "equalsData "+label(a)
    tot[key]+=1; cost[key]+=c
    if n=="equalsData": hit[key]+=bool(r[0][1])
    return r
def label(a):
    f=[]
    for x in a:
        d=x[1]
        f.append(d[0]+(str(len(d[1][1])) if d[0]=="C" else "") if isinstance(d,tuple) else str(d.k)+(str(len(d.v[1])) if d.k=="C" else ""))
    return "/".join(sorted(f))
uplc.run_builtin=wrap
def tup(d):
    k,v=d.k,d.v
    if k in "IB": return (k,v)
    if k=="C": return (k,(v[0],[tup(x) for x in v[1]]))
    if k=="L": return (k,[tup(x) for x in v])
    return (k,[(tup(a),tup(b)) for a,b in v])
def fix(t):
    if isinstance(t,tuple):
        if t and t[0]=="con" and t[1]=="data" and isinstance(t[2],(str,bytes)):
            b=bytes.fromhex(t[2]) if isinstance(t[2],str) else t[2]; r=engine.uncbor(b); r=r[0] if isinstance(r,tuple) else r; return ("con","data",tup(r))
        return tuple(fix(x) for x in t)
    return [fix(x) for x in t] if isinstance(t,list) else t
t=fix(uplc.parse(open(sys.argv[1]).read())); n=0
for runs in aw:
    for c in runs:
        n+=1; prof={}; v,m,x,s=uplc.evaluate(t,tup(c))
print(n,"runs in",len(aw),"awards; result",v)
for k,c in cost.most_common(): print(f"{k:28s} {tot[k]/len(aw):5.2f} calls  {c/len(aw):7.1f} lovelace  {c/tot[k]:6.1f} each  hits {hit[k]/len(aw):.2f}")
print("total builtins",round(sum(cost.values())/len(aw),1))
