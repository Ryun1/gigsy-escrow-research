"""jobs.py: every bit and every step of a program charged to one job. In the source {job EXPR} marks a part; a lambda goes to the job of its name (NAMES) or its part."""
import sys, re; R="/Users/xxxx/auto-research/gigsy-escrow-research/"; sys.path[:0]=[R+"candidates/c3/x-c05188/fractions",R+"lab"]; sys.setrecursionlimit(100000)
import price, uplc
from uplc import Fail, need, run_builtin, ARITY, FORCES, varint
JOBS=["open","search","sig","poster","wkey","input","pay","single","tag","dead","compare","end"]
def read(ts):
    t=ts.pop(0)
    if t in "([{":
        out={"(":[],"[":["APP"],"{":["JOB"]}[t]
        while ts[0] not in ")]}": out.append(read(ts))
        ts.pop(0); return out
    return t
def conv(x,env,job,nm):
    N=lambda k,*a,b,j=job:(k,j,b,*a)
    if isinstance(x,str):
        if x in env: i=len(env)-1-max(i for i,n in enumerate(env) if n==x); return N("var",i,b=4+varint(i+1))
        if x[0]=="#":
            t=N("bi",x[1:],b=11)
            for _ in range(FORCES.get(x[1:],0)): t=N("force",t,b=4)
            return t
        if x=="error": return N("error",b=4)
        if x=="unit": return N("con",("unit",()),b=10)
        if x in("true","false"): return N("con",("bool",x=="true"),b=15-0 if 0 else 11)
        v=int(x); return N("con",("int",v),b=10+varint(2*v))
    h=x[0]
    if h=="JOB": return conv(x[2],env,x[1],nm)
    if h=="APP":
        t=conv(x[1],env,job,nm)
        for a in x[2:]:
            aj=job; t=N("app",t,conv(a,env,job,nm),b=4)
        return t
    if h=="\\":
        ns=x[1:-1]; t=conv(x[-1],env+ns,job,nm)
        for n in reversed(ns): t=N("lam",t,b=4,j=nm.get(n,job))
        return t
    if h=="case": s=conv(x[1],env,job,nm); return N("case",s,[conv(b,env,job,nm) for b in x[2:]],b=5+len(x)-2)
    if h=="constr": return N("constr",int(x[1]),[conv(b,env,job,nm) for b in x[2:]],b=5+varint(int(x[1]))+len(x)-2)
    if h=="let":
        ns,es=x[1][0::2],x[1][1::2]
        if not ns: return conv(x[2],env,job,nm)
        j=nm.get(ns[0],job); rest=["let",x[1][2:],x[2]]
        return ("app",j,4,("lam",j,4,conv(rest,env+[ns[0]],job,nm)),conv(es[0],env,j,nm))
    raise SyntaxError(h)
def bits(t,c):
    c[t[1]]=c.get(t[1],0)+t[2]
    for a in t[3:]:
        if isinstance(a,tuple) and len(a)>2 and a[0] in("var","bi","force","error","con","app","lam","case","constr"): bits(a,c)
        elif isinstance(a,list): [bits(b,c) for b in a]
def run(t,arg,c):
    STEP=100*.0577+16000*.0000721
    def tick(j): c[j]=c.get(j,0)+STEP
    def app(f,x,j):
        if f[0]=="clo": return ev(f[1],(x,f[2]))
        need(f[0]=="bi" and f[2]==0); a=[*f[3],x]
        if len(a)<ARITY[f[1]]: return ("bi",f[1],0,a)
        r,u,m=run_builtin(f[1],a); c[j]=c.get(j,0)+m*.0577+u*.0000721; return r
    def ev(t,env):
        k,j=t[0],t[1]
        if k=="error": raise Fail
        tick(j)
        if k=="var":
            for _ in range(t[3]): env=env[1]
            return env[0]
        if k=="lam": return ("clo",t[3],env)
        if k=="con": return t[3]
        if k=="bi": return ("bi",t[3],FORCES.get(t[3],0),[])
        if k=="force": v=ev(t[3],env); return ("bi",v[1],v[2]-1,v[3])
        if k=="app": f=ev(t[3],env); return app(f,ev(t[4],env),j)
        if k=="constr": return ("constr",t[3],[ev(a,env) for a in t[4]])
        s=ev(t[3],env); bs=t[4]
        if s[0]=="constr": i,a=s[1],s[2]
        elif s[0]=="bool": i,a=int(s[1]),[]
        elif s[0]=="int": i,a=s[1],[]
        elif s[0]=="unit": i,a=0,[]
        elif s[0]=="pair": i,a=0,[s[1],s[2]]
        elif s[0]=="list": i,a=(0,[s[1][0],("list",s[1][1:])]) if s[1] else (1,[])
        else: raise Fail
        need(0<=i<len(bs)); v=ev(bs[i],env)
        for x in a: v=app(v,x,j)
        return v
    c["open"]=c.get("open",0)+STEP*2+100*.0577+100*.0000721
    return app(ev(t,None),("data",arg),"open")
def raw(d):
    k,v=d.k,d.v
    if k=="C": return (k,(v[0],[raw(a) for a in v[1]]))
    if k=="L": return (k,[raw(a) for a in v])
    if k=="M": return (k,[(raw(a),raw(b)) for a,b in v])
    return (k,v)
CTX=[raw(r[0]) for r in price.scored("escrow")]
def table(src,nm):
    toks=re.findall(r"[()\[\]{}]|[^\s()\[\]{}]+",src); x=read(toks); assert not toks,toks[:9]
    t=conv(x,[],"open",nm); b={}; bits(t,b); rr=[]
    for c in CTX: d={}; run(t,c,d); rr.append(d)
    return b,rr
