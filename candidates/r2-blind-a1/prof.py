"""prof.py FILE.src [min]: bits and average steps of every subterm (own text, steps charged where the text is)"""
import sys,re,inspect
R="/Users/xxxx/auto-research/gigsy-escrow-research"
sys.path[:0]=[R+"/lab/r2",R+"/lab"]
import engine,gen,uplc
from collections import Counter
CNT=Counter()
src=inspect.getsource(uplc.evaluate).replace("tick(k)\n","tick(k); CNT[id(t)]+=1\n").replace("def evaluate","def ev2")
ns=dict(uplc.__dict__); ns["CNT"]=CNT; exec(src,ns)
def tup(d):
    k,v=d.k,d.v
    if k in "IB": return (k,v)
    if k=="C": return (k,(v[0],[tup(x) for x in v[1]]))
    if k=="L": return (k,[tup(x) for x in v])
    return (k,[(tup(a),tup(b)) for a,b in v])
_conv=uplc.conv
def dc(t):  # decode data constants
    if t[0]=="con" and t[1]=="data" and isinstance(t[2],str): return ("con","data",tup(engine.uncbor(bytes.fromhex(t[2]))))
    return t
def walk(t):
    k=t[0]
    if k in("lam","force","delay"): return (k,walk(t[1]),*t[2:])
    if k=="app": return (k,walk(t[1]),walk(t[2]))
    if k in("case","constr"): return (k,walk(t[1]) if k=="case" else t[1],[walk(b) for b in t[2]])
    return tuple(list(dc(t)))+(object(),) if k!="error" else ("error",object())
s=open(sys.argv[1]).read(); t0=uplc.parse(s); t=walk(t0)
cfg=gen.load_config("round2"); n=0
for l in gen.priced_all(cfg,cfg.PRICED):
    for c in l.runs(): ns["ev2"](t,tup(c)); n+=1
def kids(t):
    k=t[0]
    if k in("lam","force","delay"): return [t[1]]
    if k=="app": return [t[1],t[2]]
    if k in("case",): return [t[1],*t[2]]
    if k=="constr": return t[2]
    return []
def st(t): return CNT[id(t)]/n+sum(map(st,kids(t)))
def txt(t,env):
    k=t[0]
    if k=="var": return env[len(env)-1-t[1]]
    if k=="lam": return f"\\{t[2]}."+txt(t[1],env+[t[2]])
    if k=="app": return f"[{txt(t[1],env)} {txt(t[2],env)}]"
    if k=="builtin": return t[1]
    if k=="force": return txt(t[1],env)
    if k=="case": return "(case "+" ".join(txt(b,env) for b in kids(t))+")"
    if k=="con": return "K"
    return k
mn=float(sys.argv[2]) if len(sys.argv)>2 else 40
def show(t,t0,env,d):
    b=uplc.bits(t0,0); 
    if b<mn: return
    print(f"{b:5d}b {st(t):6.1f}s "+"  "*d+txt(t,env)[:110-2*d])
    e=env+[t[2]] if t[0]=="lam" else env
    for a,a0 in zip(kids(t),kids(t0)): show(a,a0,e,d+1)
show(t,t0,[],0)
