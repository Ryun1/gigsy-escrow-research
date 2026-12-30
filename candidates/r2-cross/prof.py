"""prof.py F.src: average steps per priced award by place in the program (each node's own steps), and pad waste."""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]; sys.setrecursionlimit(100000)
import engine,uplc,gen,price
t=uplc.parse(Path(sys.argv[1]).read_text()); cfg=gen.load_config("round2"); aw,_=price.contexts(cfg)
cnt={}; cost={}
def ev(t,e):
    k=t[0]
    if k!="error": cnt[id(t)]=cnt.get(id(t),0)+1
    if k=="var": 
        for _ in range(t[1]): e=e[1]
        return e[0]
    if k=="lam": return lambda x:ev(t[1],(x,e))
    if k=="app": f=ev(t[1],e); a=ev(t[2],e); return f(a)
    if k=="force": return ev(t[1],e)
    if k=="builtin": 
        n=t[1]
        def g(*a):
            c=engine.C_[0]; r=engine.BI[n](*a); d=engine.C_[0]-c; cost[n]=cost.get(n,0)+(d>>60)*.0577+(d&((1<<60)-1))*.0000721; return r
        return engine.curry(g,engine.ARITY[n])
    if k=="constr": return ("S",t[1],[ev(x,e) for x in t[2]])
    if k=="case":
        s=ev(t[1],e); b=t[2]
        if s.__class__ is tuple and s and s[0]=="S":
            f=ev(b[s[1]],e)
            for x in s[2]: f=f(x)
            return f
        if s.__class__ is engine.P: return ev(b[0],e)(s.a)(s.b)
        if s.__class__ in(list,tuple): return ev(b[0],e)(s[0])(s[1:]) if s else ev(b[1],e)
        return ev(b[int(s)],e)
    if k=="error": raise engine.Bad
    return engine.constant(t[1],t[2])
runs=[r for c in aw for r in c]
for r in runs: ev(t,None)(r if r.__class__ is engine.D else r[0])
N=len(runs)
def show(t,env=()):
    k=t[0]; c=cnt.get(id(t),0)/N; s=f"{c:.3g}·"
    if k=="var": return s+env[len(env)-1-t[1]]
    if k=="lam": return f"{s}(\\{t[2]} {show(t[1],env+(t[2],))})"
    if k=="app": return f"[{s} {show(t[1],env)} {show(t[2],env)}]"
    if k=="force": return s+show(t[1],env)
    if k=="builtin": return s+"#"+t[1]
    if k=="case": return f"(case{s} {show(t[1],env)} "+" ".join(show(b,env) for b in t[2])+")"
    if k=="error": return "error"
    if k=="constr": return f"(constr{s}{t[1]} "+" ".join(show(b,env) for b in t[2])+")"
    return s+str(t[2])
print(show(t)); print("steps",sum(cnt.values())/N,{k:round(v/N,1) for k,v in cost.items()})
b=[]; o=uplc.bits
def pads(t,at):
    k=t[0]
    if k in("lam","force","delay"): return pads(t[1],at+4)
    if k=="app": return pads(t[2],pads(t[1],at+4))
    if k in("case","constr"):
        at=pads(t[1],at+4) if k=="case" else at+12
        if 1:
            for x in t[2]: at=pads(x,at+1)
            at+=1
        return at
    if k=="con" and t[1] in("bytes","data"): b.append((8-(at+10)%8)-1)
    return o(t,at)
e=pads(t,24); print("bits",e-24,"wasted before each constant",b,"spare at the end",7-e%8)
