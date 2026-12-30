"""what the run time of a program goes on, averaged over the priced awards: calls of each builtin, steps of each kind, calls of open"""
import sys; sys.path[:0]=['lab','lab/r2']
import uplc, gen, collections
cfg=gen.load_config('round2'); txs=gen.priced_all(cfg,cfg.PRICED)
def tup(d):
    if d.k in "IB": return (d.k,d.v)
    if d.k=="C": return ("C",(d.v[0],[tup(x) for x in d.v[1]]))
    if d.k=="L": return ("L",[tup(x) for x in d.v])
    return ("M",[(tup(a),tup(b)) for a,b in d.v])
def fix(t):   # the evaluator wants constants decoded; the only one here is [NoDatum, None]
    if t[0]=="con" and t[1]=="data": assert t[2].lower()=="82d87980d87a80"; return ("con","data",("L",[("C",(0,[])),("C",(1,[]))]))
    return tuple(fix(x) if isinstance(x,tuple) and x else [fix(y) for y in x] if isinstance(x,list) else x for x in t)
for f in sys.argv[1:]:
    t=fix(uplc.parse(open(f).read())); C=collections.Counter(); P={}; rb=uplc.run_builtin; tot=0
    def r2(n,a):
        C[n]+=1; return rb(n,a)
    uplc.run_builtin=r2
    for x in txs: v,m,c,s=uplc.evaluate(t,tup(x.runs()[0]),P); tot+=s
    uplc.run_builtin=rb; k=len(txs)
    print(f,"steps",round(tot/k,1),"runs",k); print(" calls  ",{a:round(b/k,2) for a,b in C.most_common()}); print(" lovelace",{a:round(b/k) for a,b in sorted(P.items(),key=lambda z:-z[1])})
