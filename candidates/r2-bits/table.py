"""table.py FILE.src: bits of every subterm (own source text), largest groups first by position"""
import sys; sys.path.insert(0,"lab")
import uplc
src=open(sys.argv[1]).read(); mn=int(sys.argv[2]) if len(sys.argv)>2 else 40
t=uplc.parse(src)
def sz(t): return uplc.bits(t,0)
def show(t,env):
    k=t[0]
    if k=="var": return env[-1-t[1]]
    if k=="lam":
        n=[];
        while t[0]=="lam": n.append(t[2]); t=t[1]
        return "(\\ "+" ".join(n)+" "+show(t,env+n)+")"
    if k=="app":
        a=[]
        while t[0]=="app": a.append(t[2]); t=t[1]
        return "["+" ".join(show(x,env) for x in [t,*a[::-1]])+"]"
    if k=="force": return show(t[1],env) if t[1][0] in("force","builtin") else "!"+show(t[1],env)
    if k=="builtin": return "#"+t[1]
    if k=="case": return "(case "+" ".join(show(x,env) for x in [t[1],*t[2]])+")"
    if k=="constr": return f"(constr {t[1]} "+" ".join(show(x,env) for x in t[2])+")"
    if k=="con": return str(t[2]) if t[1]!="unit" else "unit"
    return k
def kids(t):
    if t[0] in("lam","force","delay"): return [t[1]]
    if t[0]=="app": return [t[1],t[2]]
    if t[0]=="case": return [t[1],*t[2]]
    if t[0]=="constr": return t[2]
    return []
def go(t,env,d):
    b=sz(t)
    if b<mn: return
    s=show(t,env); print(f"{'  '*d}{b:5d}  {s if len(s)<110 else s[:75]+' ... '+s[-28:]}")
    e=env
    while t[0]=="lam": e=e+[t[2]]; t=t[1]
    if t[0]=="app":
        a=[]
        while t[0]=="app": a.append(t[2]); t=t[1]
        ks=[t,*a[::-1]]
    else: ks=kids(t)
    for k in ks: go(k,e,d+1)
go(t,[],0)
