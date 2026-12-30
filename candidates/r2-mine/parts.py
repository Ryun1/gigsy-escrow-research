"""parts.py FILES: bits and lovelace of execution per tagged part. (@ tag expr) in the notation tags a subtree (innermost wins)."""
import sys,re; sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent/'lab'))
import uplc,cost,ctx
from collections import defaultdict
ORDER="open lib search own onelock signer payout lovelace selfaward time tagfields result".split()
owner={}; keep=[]
_conv=uplc.conv
def conv(x,env):
    if isinstance(x,list) and x and x[0]=="@":
        t=conv(x[2],env); mark(t,x[1]); return t
    return _conv(x,env)
uplc.conv=conv
def kids(t):
    k=t[0]
    if k in("lam","force","delay"): return [t[1]]
    if k=="app": return [t[1],t[2]]
    if k=="case": return [t[1],*t[2]]
    if k=="constr": return list(t[2])
    return []
def mark(t,g):
    if id(t) in owner: return
    keep.append(t); owner[id(t)]=g
    for c in kids(t): mark(c,g)
def own_bits(t,at,acc,default):
    g=owner.get(id(t),default); k=t[0]
    def add(n): acc[g]+=n
    if k=="case" or k=="constr":
        add(4)
        if k=="case": at=own_bits(t[1],at+4,acc,g)
        else: add(uplc.varint(t[1])); at+=4+uplc.varint(t[1])
        for b in t[2]: add(1); at=own_bits(b,at+1,acc,g)
        add(1); return at+1
    if k in("lam","force","delay","app"):
        add(4); at+=4
        for c in kids(t): at=own_bits(c,at,acc,g)
        return at
    e=uplc.bits(t,at); add(e-at); return e
def run_parts(t):
    """execution lovelace per part: patched evaluator charges each step/builtin to its node's owner"""
    acc=defaultdict(float)
    S=100*.0577+16000*.0000721
    import types
    def walk(t,arg):
        def ap(f,x,g):
            if f[0]=="clo": return ev(f[1],(x,f[2]))
            if f[0]=="bi":
                uplc.need(f[2]==0); a=[*f[3],x]
                if len(a)<uplc.ARITY[f[1]]: return ("bi",f[1],0,a)
                r,c,m=uplc.run_builtin(f[1],a); acc[g]+=m*.0577+c*.0000721; return r
            raise uplc.Fail
        def ev(t,env):
            while True:
                k=t[0]
                if k=="error": raise uplc.Fail
                g=owner.get(id(t),"open"); acc[g]+=S; acc["#steps:"+g]+=1
                if k=="var":
                    e=env
                    for _ in range(t[1]): e=e[1]
                    return e[0]
                if k=="lam": return ("clo",t[1],env)
                if k=="delay": return ("del",t[1],env)
                if k=="con": return (t[1],t[2])
                if k=="builtin": return ("bi",t[1],uplc.FORCES.get(t[1],0),[])
                if k=="force":
                    v=ev(t[1],env)
                    if v[0]=="del": t,env=v[1],v[2]; continue
                    return ("bi",v[1],v[2]-1,v[3])
                if k=="app":
                    f=ev(t[1],env); x=ev(t[2],env)
                    if f[0]=="clo": t,env=f[1],(x,f[2]); continue
                    return ap(f,x,g)
                if k=="constr": return ("constr",t[1],[ev(a,env) for a in t[2]])
                s=ev(t[1],env); bs=t[2]
                if s[0]=="constr": i,args=s[1],s[2]
                elif s[0]=="bool": i,args=int(s[1]),[]
                elif s[0]=="int": i,args=s[1],[]
                elif s[0]=="unit": i,args=0,[]
                elif s[0]=="pair": i,args=0,[s[1],s[2]]
                elif s[0]=="list": i,args=(0,[s[1][0],("list",s[1][1:])]) if s[1] else (1,[])
                else: raise uplc.Fail
                uplc.need(0<=i<len(bs)); v=ev(bs[i],env)
                for a in args: v=ap(v,a,g)
                return v
        assert ap(ev(t,None),("data",arg),"open")==("unit",())
    for a in ctx.AWARDS: walk(t,a)
    n=len(ctx.AWARDS); return {k:v/n for k,v in acc.items()}
if __name__=="__main__":
    rows={}
    for p in sys.argv[1:]:
        t=cost.load(p); acc=defaultdict(int); acc["open"]+=0; own_bits(t,24,acc,"open"); ex=run_parts(t); s=cost.score(t)
        rows[p.split("/")[-1].replace(".src","")]=(acc,ex,s)
    names=list(rows); print("| part | "+" | ".join(names)+" |"); print("|---|"+"---|"*len(names))
    for g in ORDER+sorted({k for a,e,s in rows.values() for k in a}-set(ORDER)):
        print(f"| {g} | "+" | ".join(f"{rows[n][0].get(g,0)}b {rows[n][1].get('#steps:'+g,0):.0f}s {rows[n][0].get(g,0)*5.5+rows[n][1].get(g,0):.0f}L" for n in names)+" |")
    print("| total | "+" | ".join(f"{s['bits']}b {s['steps']:.0f}s {s['award']}L" for a,e,s in rows.values())+" |")
