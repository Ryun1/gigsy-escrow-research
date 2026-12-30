"""mut.py: one-edit and two-edit variants of a helper definition, as source text, with `open` in scope (never the old helper)."""
from lay import *
def show(t,env):
    k=t[0]
    if k=="var": return env[len(env)-1-t[1]]
    if k=="lam": n="q%d"%len(env); return "(\\ %s %s)"%(n,show(t[1],env+[n]))
    if k=="app": return "[%s %s]"%(show(t[1],env),show(t[2],env))
    if k=="force": return show(t[1],env)
    if k=="builtin": return "#"+t[1]
    if k=="error": return "error"
    if k=="case": return "(case %s)"%" ".join(show(b,env) for b in [t[1],*t[2]])
    if k=="constr": return "(constr %d %s)"%(t[1]," ".join(show(b,env) for b in t[2]))
    return {"int":lambda:str(t[2]),"unit":lambda:"unit","bool":lambda:str(t[2]).lower()}[t[1]]()
def cl(t):
    k=t[0]
    if k=="var": return ("var",t[1])
    if k=="lam": return ("lam",cl(t[1]))
    if k=="app": return ("app",cl(t[1]),cl(t[2]))
    if k=="force": return cl(t[1])
    if k=="case": return ("case",cl(t[1]),tuple(cl(b) for b in t[2]))
    if k=="constr": return ("constr",t[1],tuple(cl(b) for b in t[2]))
    return tuple(t)
def up(t,n=1,d=0):
    k=t[0]
    if k=="var": return ("var",t[1]+n) if t[1]>=d else t
    if k=="lam": return ("lam",up(t[1],n,d+1))
    if k=="app": return ("app",up(t[1],n,d),up(t[2],n,d))
    if k=="case": return ("case",up(t[1],n,d),tuple(up(b,n,d) for b in t[2]))
    if k=="constr": return ("constr",t[1],tuple(up(b,n,d) for b in t[2]))
    return t
B=lambda n:("builtin",n)
def here(t,d,vis):
    """replacements for the subterm t at depth d; vis = usable de Bruijn indices"""
    o=[("error",),("con","unit",()),("con","bool",False),("con","bool",True),B("headList"),B("tailList"),B("chooseList"),B("listData"),B("unListData"),B("unConstrData"),B("mkCons"),B("nullList")]
    V=[("var",i) for i in vis]; o+=V+[("lam",up(v)) for v in V]+[("lam",("var",0)),("lam",B("headList")),("lam",("con","unit",())),("lam",up(t))]
    k=t[0]; ks=[t[1]] if k=="lam" else list(t[1:]) if k=="app" else [t[1],*t[2]] if k=="case" else list(t[2]) if k=="constr" else []
    if k=="lam":
        if 0 not in fv(t[1]): o.append(up(t[1],-1))
        if t[1][0]=="lam": o.append(("lam",("lam",sw(t[1][1]))))
    else: o+=ks
    o+=[("app",t,v) for v in V]+[("app",v,t) for v in V]+[("app",B(b),t) for b in("headList","tailList","unListData","listData","unConstrData")]
    o+=[("case",t,(v,)) for v in V]+[("case",v,(t,)) for v in V]+[("case",t,(B("headList"),))]+[("constr",i,(t,)) for i in(0,1)]
    if k=="app": o.append(("app",t[2],t[1]))
    if k=="case":
        if len(t[2])==2: o+=[("case",t[1],(t[2][1],t[2][0])),("case",t[1],(t[2][0],)),("case",t[1],(t[2][1],))]
        else: o+=[("case",t[1],(t[2][0],x)) for x in [("con","unit",()),("con","bool",False),("con","bool",True),B("headList"),B("chooseList"),*V]]
    return o
def fv(t,d=0):
    k=t[0]
    if k=="var": return {t[1]-d} if t[1]>=d else set()
    if k=="lam": return fv(t[1],d+1)
    if k=="app": return fv(t[1],d)|fv(t[2],d)
    if k in("case","constr"):
        s=fv(t[1],d) if k=="case" else set()
        for b in t[2]: s|=fv(b,d)
        return s
    return set()
def sw(t,d=0):
    k=t[0]
    if k=="var": return ("var",{d:d+1,d+1:d}.get(t[1],t[1]))
    if k=="lam": return ("lam",sw(t[1],d+1))
    if k=="app": return ("app",sw(t[1],d),sw(t[2],d))
    if k=="case": return ("case",sw(t[1],d),tuple(sw(b,d) for b in t[2]))
    if k=="constr": return ("constr",t[1],tuple(sw(b,d) for b in t[2]))
    return t
def edits(t,d,hidden):
    vis=[i for i in range(d) if d-1-i not in hidden]; o=here(t,d,vis); k=t[0]
    if k=="lam": o+=[("lam",x) for x in edits(t[1],d+1,hidden)]
    if k=="app": o+=[("app",x,t[2]) for x in edits(t[1],d,hidden)]+[("app",t[1],x) for x in edits(t[2],d,hidden)]
    if k=="case":
        o+=[("case",x,t[2]) for x in edits(t[1],d,hidden)]
        for i,b in enumerate(t[2]): o+=[("case",t[1],t[2][:i]+(x,)+t[2][i+1:]) for x in edits(b,d,hidden)]
    if k=="constr":
        for i,b in enumerate(t[2]): o+=[("constr",t[1],t[2][:i]+(x,)+t[2][i+1:]) for x in edits(b,d,hidden)]
    return o
def wf(t,d):
    f=fv(t); return all(i<d for i in f)
def of(src,env):
    """parse a definition whose free names are env"""
    t=cl(uplc.parse("(\\ %s %s)"%(" ".join(env),src)))
    for _ in env: t=t[1]
    return t
def bt(t): return uplc.bits(uplc.parse(show(t,["g0","g1"]).join(["(\\ g0 g1 ",")"])),0)-8
def variants(src,env,hidden,maxbits,n=1):
    t0=of(src,env); cur=[t0]; seen={t0}
    for _ in range(n):
        nx=[]
        for t in cur:
            for x in edits(t,len(env),hidden):
                if x not in seen: seen.add(x); nx.append(x)
        cur=nx
    return [show(x,list(env)) for x in cur if wf(x,len(env)) and bt(x)<=maxbits]
if __name__=="__main__":
    v=variants(S0,["search","open"],{0},196); print(len(v)); w=variants(O0,["search","open"],{0,1},100); print(len(w)); print(v[::300][:5],w[::100][:4])
