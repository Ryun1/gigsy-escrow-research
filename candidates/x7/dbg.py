import sys; sys.path[:0]=["lab/r2","lab"]
import uplc, engine, gen, price
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg)
src=open(sys.argv[1]).read()
def dec(t):
    if isinstance(t,tuple):
        if t[:2]==('con','data'): return ('con','data',('L',[('C',(0,[])),('C',(1,[]))]))
        return tuple(dec(x) for x in t)
    return [dec(x) for x in t] if isinstance(t,list) else t
import re
# replace (case A ..) scrutinee probes: truncate at the n-th failure by tracing builtins
log=[]
rb=uplc.run_builtin
def tr(n,a):
    try: r=rb(n,a)
    except Exception as e: log.append((n,"FAIL",str(a)[:300])); raise
    log.append((n,str(r[0])[:90])); return r
uplc.run_builtin=tr
def cv(d):
    if d.k in "IB": return (d.k,d.v)
    if d.k=="C": return ("C",(d.v[0],[cv(x) for x in d.v[1]]))
    if d.k=="L": return ("L",[cv(x) for x in d.v])
    return ("M",[(cv(a),cv(b)) for a,b in d.v])
c=cv(aw[int(sys.argv[2])][0])
try: print(uplc.evaluate(dec(uplc.parse(src)),c)[0])
except uplc.Fail: print("Fail")
for l in log[-12:]: print(l)
