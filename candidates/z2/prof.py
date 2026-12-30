"""prof.py FILE.src: lovelace of run time per node kind and builtin over the 12 priced awards"""
import sys; sys.path[:0]=['lab','lab/r2']
import uplc, engine, gen, price
def conv(d):
    k,v=d.k,d.v
    if k=='C': return ('C',(v[0],[conv(x) for x in v[1]]))
    if k=='L': return ('L',[conv(x) for x in v])
    if k=='M': return ('M',[(conv(a),conv(b)) for a,b in v])
    return (k,v)
def fix(t):
    if not isinstance(t,(tuple,list)): return t
    if t and t[0]=='con' and t[1]=='data': return ('con','data',conv(engine.uncbor(bytes.fromhex(t[2]))))
    return type(t)(fix(x) for x in t)
cfg=gen.load_config('round2'); aw,_=price.contexts(cfg)
for f in sys.argv[1:]:
    t=fix(uplc.parse(open(f).read())); P={}
    for runs in aw:
        for c in runs: uplc.evaluate(t,conv(c),P)
    n=len(aw); print(f, {k:round(v/n,1) for k,v in sorted(P.items(),key=lambda x:-x[1])}, 'total',round(sum(P.values())/n))
