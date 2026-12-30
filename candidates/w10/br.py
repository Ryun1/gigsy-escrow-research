"""bits per let binding / per lambda-body chain, for my own files; steps by kind on a priced award"""
import sys; sys.path[:0]=['lab','lab/r2']
import uplc
t=uplc.parse(open(sys.argv[1]).read()); mn=int(sys.argv[2]) if len(sys.argv)>2 else 60
def sz(t): return uplc.bits(t,0)
def label(t):
    k=t[0]
    if k=="var": return t[2]
    if k=="builtin": return "#"+t[1]
    if k=="force" : return label(t[1])
    if k=="con": return str(t[2])
    if k=="lam": 
        n=[]
        while t[0]=="lam": n.append(t[2]); t=t[1]
        return "\\"+" ".join(n)+". "+label(t)[:40]
    if k=="app": return "["+label(t[1])+" "+label(t[2])[:40]+"]"
    if k=="case": return "case "+label(t[1])[:50]
    return k
def walk(t,d):
    if sz(t)<mn: return
    print("  "*d+str(sz(t)),label(t)[:110])
    k=t[0]
    while t[0]=="lam": t=t[1]
    k=t[0]
    if k in("force","delay"): walk(t[1],d+1)
    if k=="app": walk(t[1],d+1); walk(t[2],d+1)
    if k=="case": walk(t[1],d+1); [walk(b,d+1) for b in t[2]]
walk(t,0)
