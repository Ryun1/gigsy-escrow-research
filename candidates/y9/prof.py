import sys; sys.path.insert(0,'lab/r2'); sys.path.insert(0,'lab')
import uplc, engine, gen
cfg=gen.load_config('round2')
def tup(d):
    k,v=d.k,d.v
    if k in 'IB': return (k,v)
    if k=='C': return (k,(v[0],[tup(x) for x in v[1]]))
    if k=='L': return (k,[tup(x) for x in v])
    return (k,[(tup(a),tup(b)) for a,b in v])
for f in sys.argv[1:]:
    t=uplc.parse(open(f).read()); P={}; n=0
    for tx in gen.priced_all(cfg,cfg.PRICED):
        uplc.evaluate(t,tup(tx.runs()[0]),P); n+=1
    print(f,{k:round(v/n) for k,v in sorted(P.items(),key=lambda x:-x[1])}, round(sum(P.values())/n))
