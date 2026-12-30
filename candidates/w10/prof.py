"""steps by region (K, H, E, F, J bodies, rest) on the priced awards"""
import sys; sys.path[:0]=['lab','lab/r2']
import uplc, gen, engine
cfg=gen.load_config('round2')
def conv(d):
    k,v=d.k,d.v
    if k=="C": return ("C",(v[0],[conv(x) for x in v[1]]))
    if k=="L": return ("L",[conv(x) for x in v])
    if k=="M": return ("M",[(conv(a),conv(b)) for a,b in v])
    return (k,v)
t=uplc.parse(open(sys.argv[1]).read())
# tag nodes by the enclosing let-bound helper
own={}
def mark(t,n):
    if not isinstance(t,tuple) or not t or t[0]=="con": return
    own[id(t)]=n
    if t[0]=="app" and t[1][0]=="lam" and t[1][2][0].isupper():
        own[id(t[1])]=n; mark(t[1][1],n); mark(t[2],t[1][2]); return
    for x in t[1:]:
        if isinstance(x,tuple): mark(x,n)
        elif isinstance(x,list): [mark(y,n) for y in x]
mark(t,"main")
cnt={}; import types
src=open('lab/uplc.py').read().replace("            tick(k)\n","            tick(k); CNT[OWN.get(id(t),'?')]=CNT.get(OWN.get(id(t),'?'),0)+1\n").replace("ROOT = Path(__file__).resolve().parent.parent","ROOT = Path('.').resolve()")
m=types.ModuleType("u2"); m.CNT=cnt; m.OWN=own; exec(compile(src,"u2","exec"),m.__dict__)
P={}; n=0; S=0
for s in gen.priced_all(cfg,cfg.PRICED):
    for r in s.runs(): _,me,c,st=m.evaluate(t,conv(r),P); n+=1; S+=st
print("steps",S/n,{k:round(v/n,1) for k,v in cnt.items()})
print({k:round(v/n,1) for k,v in sorted(P.items(),key=lambda p:-p[1])})
