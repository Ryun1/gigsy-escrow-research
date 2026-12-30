import sys
sys.path[:0]=["lab","lab/r2"]
import uplc, gen, price
cfg=gen.load_config("round2"); aw,_=price.contexts(cfg)
def conv(d):
    k=d.k; v=d.v
    if k in "IB": return (k,v)
    if k=="C": return ("C",(v[0],[conv(x) for x in v[1]]))
    if k=="L": return ("L",[conv(x) for x in v])
    return ("M",[(conv(a),conv(b)) for a,b in v])
t=uplc.parse(open(sys.argv[1]).read()); prof={}
for a in aw:
    c=a[0] if isinstance(a,(list,tuple)) else a
    r=uplc.evaluate(t,conv(c),prof)
for k,v in sorted(prof.items(),key=lambda p:-p[1]): print(f"{k:22}{v/len(aw):8.1f}")
