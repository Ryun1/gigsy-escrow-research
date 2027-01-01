"""nodes.py FILE.src: node by node, indented: own bits, steps and builtin run, on scored transaction 1 and 2; then totals of each marked part of tl-fA."""
import sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent)); import tab,uplc
src=open(sys.argv[1]).read(); t=uplc.parse(src)
def run(arg):
    st={}; bl={}
    def tick(n): st[id(n)]=st.get(id(n),0)+1
    def apply(f,x):
        if f[0]=="clo": return ev(f[1],(x,f[2]))
        assert f[0]=="bi" and f[2]==0; a=[*f[3],x]
        if len(a)<uplc.ARITY[f[1]]: return ("bi",f[1],0,a,f[4])
        r,c,m=uplc.run_builtin(f[1],a); bl[f[4]]=bl.get(f[4],0)+m*.0577+c*.0000721; return r
    def ev(t,env):
        k=t[0]; tick(t)
        if k=="var":
            for _ in range(t[1]): env=env[1]
            return env[0]
        if k=="lam": return ("clo",t[1],env)
        if k=="con": return (t[1],t[2])
        if k=="builtin": return ("bi",t[1],uplc.FORCES.get(t[1],0),[],id(t))
        if k=="force": v=ev(t[1],env); return ("bi",v[1],v[2]-1,v[3],v[4])
        if k=="app": f=ev(t[1],env); return apply(f,ev(t[2],env))
        s=ev(t[1],env)
        i,a=(int(s[1]),[]) if s[0]=="bool" else (0,[s[1],s[2]]) if s[0]=="pair" else (0,[s[1][0],("list",s[1][1:])])
        v=ev(t[2][i],env)
        for x in a: v=apply(v,x)
        return v
    assert apply(ev(t,None),("data",arg))==("unit",()); return st,bl
R=[run(c) for c in tab.SC]
def own(n): return uplc.bits(n,0)-sum(uplc.bits(k,0) for k in kids(n))
def kids(n): return [n[1]] if n[0] in("lam","force") else [n[1],n[2]] if n[0]=="app" else [n[1],*n[2]] if n[0]=="case" else []
def show(n,d,names):
    k=n[0]; txt={"var":lambda:names[-1-n[1]],"lam":lambda:"\\ "+n[2],"app":lambda:"apply","case":lambda:"case","force":lambda:"force","builtin":lambda:"#"+n[1]}.get(k,lambda:str(n[2]))()
    print(f"{own(n):5}{R[0][0].get(id(n),0):6}{R[1][0].get(id(n),0):6}{R[0][1].get(id(n),0):9.2f}{R[1][1].get(id(n),0):9.2f}  {'. '*d}{txt}")
    for c in kids(n): show(c,d+1,names+[n[2]] if k=="lam" else names)
print(" bits steps1 steps2 builtin1 builtin2"); show(t,0,[])
def tot(n):
    a=[own(n),R[0][0].get(id(n),0),R[0][1].get(id(n),0),R[1][0].get(id(n),0),R[1][1].get(id(n),0)]
    for c in kids(n): a=[x+y for x,y in zip(a,tot(c))]
    return a
a=tot(t); print("total",a[0]+24,"bits with the version;",a[1],a[3],"steps + 1 to apply it + 1 for the context;",round(a[2],2),round(a[4],2),"builtins")
