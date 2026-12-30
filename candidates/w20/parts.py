"""parts.py FILE..: bits and average award steps of each program by region (each node counted in the innermost region it belongs to)."""
import sys; sys.path[:0]=["lab/r2","lab"]; sys.setrecursionlimit(100000)
import runpy,io,contextlib,uplc
from collections import Counter
def has(t,p):
    if p(t): return True
    k=t[0]; ks=[t[1]] if k in("lam","force") else [t[1],t[2]] if k=="app" else [t[1],*t[2]] if k=="case" else t[2] if k=="constr" else []
    return any(has(x,p) for x in ks)
def kids(t):
    k=t[0]; return [t[1]] if k in("lam","force") else [t[1],t[2]] if k=="app" else [t[1],*t[2]] if k=="case" else list(t[2]) if k=="constr" else []
bi=lambda n:(lambda t:t[0]=="builtin" and t[1]==n)
for f in sys.argv[1:]:
    sys.argv=["prof",f]; b=io.StringIO()
    with contextlib.redirect_stdout(b): g=runpy.run_path("candidates/r2-cross/prof.py")
    cnt=g["cnt"]; n=len(g["runs"])/len(g["aw"]); bits=Counter(); st=Counter(); names={"search":"search","open":"opener","all":"opener","two":"opener"}
    own=lambda t:uplc.bits(t,24)-24-sum(uplc.bits(x,24)-24 for x in kids(t))
    def go(t,r):
        k=t[0]
        if k=="con": r=r
        bits[r]+=0 if k=="con" else own(t); st[r]+=cnt.get(id(t),0)
        if k=="con": bits["constants"]+=uplc.bits(t,24)-24
        if k=="app" and t[1][0]=="lam" and t[1][2] in names: go(t[1],r); go(t[2],names[t[1][2]]); return
        if k=="app" and has(t[1],bi("constrData")) and t[1][0]=="app" and has(t[1][1],bi("constrData")) and t[1][1][0] in("builtin","force"): go(t[1],"payment"); go(t[2],"payment"); return
        if k=="case":
            go(t[1],r)
            for x in t[2]:
                refund=has(x,bi("lessThanEqualsInteger")) and not has(x,bi("equalsData"))
                go(x,"refund" if refund and r!="refund" else r)
            return
        if r=="payment" and k=="app" and t[1][0]=="app" and has(t[1][1],lambda z:z[0]=="var") and t[1][1][0]=="var": go(t[1],"lock value"); go(t[2],"lock value"); return
        if r=="payment" and k=="app" and t[1][0]=="var": go(t[1],"lock value"); go(t[2],"lock value"); return
        for x in kids(t): go(x,r)
    go(g["t"],"context, signers, winner, end")
    runs=len(g["aw"])
    print(f.split("/")[-1],"total",uplc.bits(g["t"]),"bits"); 
    for r in bits: print(f"   {r:32s} {bits[r]:5d} bits {st[r]/runs:7.1f} steps")
