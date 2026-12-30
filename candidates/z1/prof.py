"""prof.py FILE [min]: inclusive cost tree: size (bits), size lovelace, run lovelace averaged over priced awards"""
import sys; sys.path[:0]=["lab","lab/r2"]; sys.setrecursionlimit(100000)
import uplc, engine, gen, price
from uplc import *
cfg=gen.load_config("round2"); aw,_=price.contexts(cfg)
def tup(d):
    k,v=d.k,d.v
    if k in "IB": return (k,v)
    if k=="C": return (k,(v[0],[tup(x) for x in v[1]]))
    if k=="L": return (k,[tup(x) for x in v])
    return (k,[(tup(a),tup(b)) for a,b in v])
def dec(h):
    return tup(engine.uncbor(bytes.fromhex(h)))
st=.0577*100+.0000721*16000
cost={}
def run(t,arg):
    def add(t,c): cost[id(t)]=cost.get(id(t),0)+c
    def apply(f,x,t):
        if f[0]=="clo": return ev(f[1],(x,f[2]))
        assert f[0]=="bi" and f[2]==0,"bad apply"
        a=[*f[3],x]
        if len(a)<ARITY[f[1]]: return ("bi",f[1],0,a)
        r,c,m=run_builtin(f[1],a); add(t,m*.0577+c*.0000721); return r
    def ev(t,env):
        k=t[0]
        if k=="error": raise Fail
        add(t,st)
        if k=="var":
            e=env
            for _ in range(t[1]): e=e[1]
            return e[0]
        if k=="lam": return ("clo",t[1],env)
        if k=="delay": return ("del",t[1],env)
        if k=="con": return (t[1],dec(t[2])) if t[1]=="data" else (t[1],t[2])
        if k=="builtin": return ("bi",t[1],FORCES.get(t[1],0),[])
        if k=="force":
            v=ev(t[1],env)
            return ev(v[1],v[2]) if v[0]=="del" else ("bi",v[1],v[2]-1,v[3])
        if k=="app":
            f=ev(t[1],env); return apply(f,ev(t[2],env),t)
        if k=="constr": return ("constr",t[1],[ev(a,env) for a in t[2]])
        s=ev(t[1],env); bs=t[2]
        if s[0]=="constr": i,a=s[1],s[2]
        elif s[0]=="bool": i,a=int(s[1]),[]
        elif s[0]=="int": i,a=s[1],[]
        elif s[0]=="unit": i,a=0,[]
        elif s[0]=="pair": i,a=0,[s[1],s[2]]
        elif s[0]=="list": i,a=(0,[s[1][0],("list",s[1][1:])]) if s[1] else (1,[])
        v=ev(bs[i],env)
        for x in a: v=apply(v,x,t)
        return v
    r=ev(("app",t,("con","data",None)) if 0 else t,None); r=apply(r,("data",arg),t); return r
t=parse(open(sys.argv[1]).read()); lim=float(sys.argv[2]) if len(sys.argv)>2 else 60
n=0
for rs in aw:
    for d in rs: assert run(t,tup(d))[0]=="unit"; n+=1
def kids(t): return [x for y in t[1:] for x in (y if isinstance(y,list) else [y]) if isinstance(x,tuple)and x and isinstance(x[0],str) and x[0] in("var","lam","app","force","delay","builtin","error","case","constr","con")]
def inc(t): return cost.get(id(t),0)/n+sum(inc(k) for k in kids(t))
names=[]
def show(t,d,env):
    b=bits(t,0); r=inc(t); tot=b*5.5+r
    if tot<lim: return
    if t[0]=="lam": e2=env+[t[2]]
    else: e2=env
    s=text(t,tuple(env))
    lab={"lam":"\\"+(t[2] if t[0]=="lam" else ""),"case":"case","app":"app"}.get(t[0],s)
    print(f"{'  '*min(d,30)}{lab:12s} {b}b {r:.0f} ={tot:.0f}   {s[:50] if t[0] not in('lam',) else ''}")
    for k in kids(t): show(k,d+1,e2)
print("total run",round(inc(t)),"n",n); show(t,0,[])
