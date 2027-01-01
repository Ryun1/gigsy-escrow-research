"""prof.py FILE.src: steps and builtin costs, per scored transaction"""
import sys,json; sys.path[:0]=['/Users/xxxx/auto-research/gigsy-escrow-research/lab','/Users/xxxx/auto-research/gigsy-escrow-research/lab/r2']
import uplc,engine
d=json.load(open('/Users/xxxx/auto-research/gigsy-escrow-research/lab/c3/work/shop.json'))
def conv(x):
    k,v=x.k,x.v
    if k=='C': return ('C',(v[0],[conv(y) for y in v[1]]))
    if k=='L': return ('L',[conv(y) for y in v])
    if k=='M': return ('M',[(conv(a),conv(b)) for a,b in v])
    return (k,v)
for r in d['rows']:
    if r['scored']:
        for c in r['runs']:
            p={}; res=uplc.evaluate(uplc.parse(open(sys.argv[1]).read()),conv(engine.uncbor(bytes.fromhex(c))),p); print(res[1:],{k:round(v,1) for k,v in sorted(p.items(),key=lambda z:-z[1])})
