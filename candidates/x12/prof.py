"""prof.py FILE.src: average visits per source node on the priced awards (steps), shown as tree with inclusive totals"""
import sys
sys.path.insert(0,"lab");sys.path.insert(0,"lab/r2")
import uplc,gen,engine,price
def cv(d):
    if d.k=="C": return ("C",(d.v[0],[cv(x) for x in d.v[1]]))
    if d.k=="L": return ("L",[cv(x) for x in d.v])
    if d.k=="M": return ("M",[(cv(a),cv(b)) for a,b in d.v])
    return (d.k,d.v)
cfg=gen.load_config("round2"); C=[cv(c) for r in price.contexts(cfg)[0] for c in r]
t=uplc.parse(open(sys.argv[1]).read()); cnt={}
import re
src=open("lab/uplc.py").read()
# instrument: count node visits
src=src.replace("            tick(k)\n","            tick(k); CNT[id(t)]=CNT.get(id(t),0)+1\n",1).replace("Path(__file__)","Path('lab/uplc.py')")
m={"__name__":"u","CNT":cnt,"__file__":"lab/uplc.py"}; exec(compile(src,"u","exec"),m)
S=0
for c in C: S+=m["evaluate"](t,c)[3]
n=len(C)
def kids(t):
    k=t[0]
    if k in("lam","force","delay"): return [t[1]]
    if k=="app": return [t[1],t[2]]
    if k=="case": return [t[1],*t[2]]
    if k=="constr": return t[2]
    return []
def tot(t): return cnt.get(id(t),0)+sum(map(tot,kids(t)))
def short(t):
    k=t[0]
    if k=="var": return t[2]
    if k=="lam":
        ns=[]
        while t[0]=="lam": ns.append(t[2]); t=t[1]
        return "(\\ "+" ".join(ns)+" "+short(t)+")"
    if k=="app":
        a=[]
        while t[0]=="app": a.append(t[2]); t=t[1]
        return "["+" ".join(map(short,[t,*a[::-1]]))+"]"
    if k=="force": return short(t[1])
    if k=="builtin": return "#"+t[1]
    if k=="case": return "(case "+" ".join(map(short,[t[1],*t[2]]))+")"
    if k=="constr": return f"(constr {t[1]} "+" ".join(map(short,t[2]))+")"
    return k if k=="error" else str(t[2])
def show(t,d=0):
    s=short(t)
    print(f"{tot(t)/n:7.1f} {uplc.bits(t,0) if t[0]!='con' else 0:5d} "+"  "*d+s[:110-2*d])
    if len(s)<30: return
    if t[0]=="lam":
        while t[0]=="lam": t=t[1]
        show(t,d+1); return
    if t[0]=="app":
        a=[]
        while t[0]=="app": a.append(t[2]); t=t[1]
        for x in [t,*a[::-1]]: show(x,d+1)
        return
    for x in kids(t): show(x,d+1)
show(t); print("steps",S/n)
k={}
def walk(t):
    k[t[0] if t[0]!="builtin" else "#"+t[1]]=k.get(t[0] if t[0]!="builtin" else "#"+t[1],0)+cnt.get(id(t),0)/n
    for x in kids(t): walk(x)
walk(t); print({a:round(b,1) for a,b in sorted(k.items(),key=lambda x:-x[1])})
