"""prof.py FILE.src: inclusive cost (lovelace: bits, steps, builtins) per subterm over the priced awards"""
import sys; sys.path[:0]=["lab/r2","lab"]
import engine, gen, price, uplc
cfg=gen.load_config("round2"); aw,_=price.contexts(cfg)
t=uplc.parse(open(sys.argv[1]).read()); cut=int(sys.argv[2]) if len(sys.argv)>2 else 60
cnt={}; path={}
def totup(d):
    k,v=d.k,d.v
    if k in "IB": return (k,v)
    if k=="C": return (k,(v[0],[totup(x) for x in v[1]]))
    if k=="L": return (k,[totup(x) for x in v])
    return (k,[(totup(a),totup(b)) for a,b in v])
import inspect
# count executions of each node by wrapping ticks: re-implement small CEK
def ev(t,env):
    while True:
        cnt[id(t)]=cnt.get(id(t),0)+1; k=t[0]
        if k=="error": raise uplc.Fail
        if k=="var":
            for _ in range(t[1]): env=env[1]
            return env[0]
        if k=="lam": return ("clo",t[1],env)
        if k=="delay": return ("del",t[1],env)
        if k=="con":
            if t[1]=="data": return ("data",totup(engine.uncbor(bytes.fromhex(t[2]))))
            return (t[1],t[2])
        if k=="builtin": return ("bi",t[1],uplc.FORCES.get(t[1],0),[],t)
        if k=="force":
            v=ev(t[1],env)
            if v[0]=="del": t,env=v[1],v[2]; continue
            return ("bi",v[1],v[2]-1,v[3],v[4])
        if k=="app":
            f=ev(t[1],env); x=ev(t[2],env)
            if f[0]=="clo": t,env=f[1],(x,f[2]); continue
            return ap(f,x)
        if k=="constr": return ("constr",t[1],[ev(a,env) for a in t[2]])
        s=ev(t[1],env); bs=t[2]
        if s[0]=="constr": i,a=s[1],s[2]
        elif s[0]=="bool": i,a=int(s[1]),[]
        elif s[0]=="int": i,a=s[1],[]
        elif s[0]=="unit": i,a=0,[]
        elif s[0]=="pair": i,a=0,[s[1],s[2]]
        elif s[0]=="list": i,a=(0,[s[1][0],("list",s[1][1:])]) if s[1] else (1,[])
        if not i<len(bs): raise uplc.Fail
        if not a: t=bs[i]; continue
        v=ev(bs[i],env)
        for x in a[:-1]: v=ap(v,x)
        if v[0]=="clo": t,env=v[1],(a[-1],v[2]); continue
        return ap(v,a[-1])
def ap(f,x):
    if f[0]=="clo": return ev(f[1],(x,f[2]))
    a=[*f[3],x]
    if len(a)<uplc.ARITY[f[1]]: return ("bi",f[1],0,a,f[4])
    r,c,m=uplc.run_builtin(f[1],a); bi[id(f[4])]=bi.get(id(f[4]),0)+m*.0577+c*.0000721; return r
bi={}
import threading
sys.setrecursionlimit(100000)
n=0
for runs in aw:
    for r in runs:
        n+=1; ap(ev(t,None),("data",totup(r)))
def rec(t,at=0):
    b0=uplc.bits(t); own=cnt.get(id(t),0)/n*6.92; b=bi.get(id(t),0)/n; kids=[]
    k=t[0]
    if k in("lam","force","delay"): kids=[t[1]]
    elif k=="app": kids=[t[1],t[2]]
    elif k=="case": kids=[t[1],*t[2]]
    elif k=="constr": kids=t[2]
    rs=[rec(x) for x in kids]
    return dict(t=t,bits=b0-24,st=own+sum(r["st"] for r in rs),bi=b+sum(r["bi"] for r in rs),k=rs,own=own)
def tx(t):
    k=t[0]
    return {"var":lambda:t[2] if len(t)>2 else "v","builtin":lambda:"#"+t[1],"con":lambda:str(t[2])[:20]}.get(k,lambda:k+(" "+t[2] if k=="lam" else ""))()
def one(t):
    s=[]
    def go(t):
        k=t[0]
        if k=="app": s.append("[");go(t[1]);s.append(" ");go(t[2]);s.append("]")
        elif k in("force",): go(t[1])
        elif k=="lam": s.append("\\"+t[2]+".");go(t[1])
        elif k=="case": s.append("case(");go(t[1]);s.append(")");[ (s.append("{"),go(b),s.append("}")) for b in t[2]]
        else: s.append(tx(t))
    go(t); return "".join(s)[:110]
def pr(r,d=0):
    tot=r["bits"]*5.5+r["st"]+r["bi"]
    if tot<cut: return
    print(f"{tot:7.0f} {r['bits']:5d}b {r['st']:6.0f}s {r['bi']:5.0f}u {' '*d}{one(r['t'])}")
    if r["t"][0]=="app":
        # flatten spine
        x=r; a=[]
        while x["t"][0]=="app": a.append(x["k"][1]); x=x["k"][0]
        pr(x,d+1); [pr(y,d+1) for y in a[::-1]]
    else: [pr(y,d+1) for y in r["k"]]
pr(rec(t))
