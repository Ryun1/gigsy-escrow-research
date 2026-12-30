"""prof.py FILE.src: where the evaluated steps go. Prints the term, indented, with average evaluations per node and per subtree own text."""
import sys, re
sys.path[:0]=["lab/r2","lab"]
import engine, gen, price, uplc
cfg=gen.load_config("round2"); AW,RF=price.contexts(cfg)
def totup(d):
    k,v=d.k,d.v
    if k in "IB": return (k,v)
    if k=="C": return (k,(v[0],[totup(x) for x in v[1]]))
    if k=="L": return (k,[totup(x) for x in v])
    return (k,[(totup(a),totup(b)) for a,b in v])
def show(t,cnt,ind=0,env=()):
    c=cnt.get(id(t),0); k=t[0]
    def T(t,env):
        """one-line text with counts"""
        k=t[0]
        if k=="var": return env[len(env)-1-t[1]]
        if k=="lam":
            ns=[];e=env
            while t[0]=="lam": ns.append(t[2]); e=(*e,t[2]); t=t[1]
            return "(\\ "+" ".join(ns)+" "+T(t,e)+")"
        if k=="app":
            a=[]
            while t[0]=="app": a.append(T(t[2],env)); t=t[1]
            return "["+" ".join([T(t,env)]+a[::-1])+"]"
        if k=="force":
            while t[0]=="force": t=t[1]
            return "#"+t[1]
        if k=="builtin": return "#"+t[1]
        if k=="case": return "(case "+" ".join(T(x,env) for x in [t[1],*t[2]])+")"
        if k=="constr": return "(constr "+" ".join([str(t[1])]+[T(x,env) for x in t[2]])+")"
        return "error" if k=="error" else str(t[2])
    def sub(t):
        """(subtree total steps, bits)"""
        n=cnt.get(id(t),0)
        for x in kids(t): n+=sub(x)
        return n
    def kids(t):
        k=t[0]
        if k in("lam","force","delay"): return [t[1]]
        if k=="app": return [t[1],t[2]]
        if k=="case": return [t[1],*t[2]]
        if k=="constr": return t[2]
        return []
    def go(t,env,ind):
        s=T(t,env); n=sub(t); own=cnt.get(id(t),0); b=uplc.bits(t,0)
        print(f"{n:7.1f} {own:5.1f} {b:5d}b  {'  '*ind}{s if len(s)<100 else s[:97]+'...'}")
        if len(s)<30: return
        e=env
        while t[0]=="lam": e=(*e,t[2]); t=t[1]; 
        for x in kids(t): go(x,e,ind+1)
    go(t,env,ind)
def main(f):
    t=uplc.parse(open(f).read()); cnt={}; B={}; steps=0
    al=[a for r in AW for a in r]
    import types
    # instrument by a wrapper evaluator
    for a in al:
        run(t,("data",totup(a)),cnt,B)
    n=len(al)
    for k in cnt: cnt[k]/=n
    show(t,cnt)
    print("total steps",sum(cnt.values())+1+2,"runs",n); print("builtins",{k:(round(v[0]/n,2),round(v[1]/n,1)) for k,v in B.items()}, "sum",round(sum(v[1] for v in B.values())/n,1))
def run(t,arg,cnt,B):
    U=uplc
    def apply(f,x):
        if f[0]=="clo": return ev(f[1],(x,f[2]))
        assert f[0]=="bi" and f[2]==0,f[0]
        a=[*f[3],x]
        if len(a)<U.ARITY[f[1]]: return ("bi",f[1],0,a)
        r,c,m=U.run_builtin(f[1],a); q=B.setdefault(f[1],[0,0]); q[0]+=1; q[1]+=m*.0577+c*.0000721
        return r
    def ev(t,env):
        k=t[0]; assert k!="error"
        cnt[id(t)]=cnt.get(id(t),0)+1
        if k=="var":
            e=env
            for _ in range(t[1]): e=e[1]
            return e[0]
        if k=="lam": return ("clo",t[1],env)
        if k=="con": return ("data",totup(engine.uncbor(bytes.fromhex(t[2])))) if t[1]=="data" else (t[1],t[2])
        if k=="builtin": return ("bi",t[1],U.FORCES.get(t[1],0),[])
        if k=="force": v=ev(t[1],env); return ("bi",v[1],v[2]-1,v[3])
        if k=="app": f=ev(t[1],env); return apply(f,ev(t[2],env))
        if k=="constr": return ("constr",t[1],[ev(a,env) for a in t[2]])
        s=ev(t[1],env); bs=t[2]
        if s[0]=="constr": i,ar=s[1],s[2]
        elif s[0]=="bool": i,ar=int(s[1]),[]
        elif s[0]=="int": i,ar=s[1],[]
        elif s[0]=="unit": i,ar=0,[]
        elif s[0]=="pair": i,ar=0,[s[1],s[2]]
        elif s[0]=="list": i,ar=(0,[s[1][0],("list",s[1][1:])]) if s[1] else (1,[])
        else: raise U.Fail
        v=ev(bs[i],env)
        for a in ar: v=apply(v,a)
        return v
    apply(ev(t,None),arg)
if __name__=="__main__": main(sys.argv[1])
