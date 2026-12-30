"""inclusive cost per source subtree (size + steps + builtins), averaged over the priced awards"""
import sys
sys.path[:0]=['lab','lab/r2']
import uplc, gen, engine
from pathlib import Path
U=uplc
t=U.parse(Path(sys.argv[1]).read_text()); lim=float(sys.argv[2]) if len(sys.argv)>2 else 100
cfg=gen.load_config('round2'); aw=[gen.priced(cfg,s) for s in cfg.PRICED]
aw=gen.priced_all(cfg,cfg.PRICED)
def tup(d):
    if d.k=="C": return ("C",(d.v[0],[tup(x) for x in d.v[1]]))
    if d.k=="L": return ("L",[tup(x) for x in d.v])
    if d.k=="M": return ("M",[(tup(a),tup(b)) for a,b in d.v])
    return (d.k,d.v)
ev={}; bc={}
sys.setrecursionlimit(10**6)
def run(arg):
    def tick(t): ev[id(t)]=ev.get(id(t),0)+1
    def apply(f,x,node):
        if f[0]=="clo": return go(f[1],(x,f[2]))
        if f[0]=="bi":
            U.need(f[2]==0); a=[*f[3],x]
            if len(a)<U.ARITY[f[1]]: return ("bi",f[1],0,a)
            r,c,m=U.run_builtin(f[1],a); bc[id(node)]=bc.get(id(node),0)+m*.0577+c*.0000721; return r
        raise U.Fail
    def go(t,env):
        k=t[0]
        if k=="error": raise U.Fail
        tick(t)
        if k=="var":
            e=env
            for _ in range(t[1]): e=e[1]
            return e[0]
        if k=="lam": return ("clo",t[1],env)
        if k=="con": return (t[1],t[2]) if t[1]!="data" else ("data",tup(engine.uncbor(bytes.fromhex(t[2]))) if not isinstance(t[2],tuple) else t[2])
        if k=="builtin": return ("bi",t[1],U.FORCES.get(t[1],0),[])
        if k=="force": v=go(t[1],env); return ("bi",v[1],v[2]-1,v[3])
        if k=="app": f=go(t[1],env); x=go(t[2],env); return apply(f,x,t)
        s=go(t[1],env); bs=t[2]
        if s[0]=="bool": i,a=int(s[1]),[]
        elif s[0]=="int": i,a=s[1],[]
        elif s[0]=="pair": i,a=0,[s[1],s[2]]
        elif s[0]=="list": i,a=(0,[s[1][0],("list",s[1][1:])]) if s[1] else (1,[])
        v=go(bs[i],env)
        for x in a: v=apply(v,x,t)
        return v
    assert apply(go(t,None),("data",arg),t)[0]=="unit"
n=0
for x in aw:
    run(tup(x.runs()[0])); n+=1
def kids(t):
    k=t[0]
    if k in("lam","force","delay"): return [t[1]]
    if k=="app": return [t[1],t[2]]
    if k in("case",): return [t[1],*t[2]]
    return []
def tot(t,at=24):
    b=U.bits(t,0) if t[0]!="con" else U.bits(t,at)-at
    e=0;c=0;st=[t]
    while st:
        x=st.pop(); e+=ev.get(id(x),0)/n; c+=bc.get(id(x),0)/n; st+=kids(x)
    return b,e,c
def show(t,env,ind):
    b,e,c=tot(t); full=b*5.5+e*6.92+c
    if full<lim: return
    print(f"{'  '*ind}{full:6.0f} = {b:4d}b {e:5.1f}st {c:5.0f}bi  {U.text(t,env)[:90]}")
    for x in kids(t): show(x,(*env,f"v{len(env)}") if t[0]=="lam" else env,ind+1)
show(t,(),0)
