"""tree.py FILE [MIN]: every subterm with its bits (constants without padding) and average award steps, inclusive."""
import sys; sys.path[:0]=["lab/r2","lab"]; sys.setrecursionlimit(100000)
import runpy,io,contextlib,uplc
f=sys.argv[1]; mn=int(sys.argv[2]) if len(sys.argv)>2 else 30
sys.argv=["prof",f]; b=io.StringIO()
with contextlib.redirect_stdout(b): g=runpy.run_path("candidates/r2-cross/prof.py")
cnt=g["cnt"]; n=len(g["aw"])
def kids(t):
    k=t[0]; return [t[1]] if k in("lam","force","delay") else [t[1],t[2]] if k=="app" else [t[1],*t[2]] if k=="case" else list(t[2]) if k=="constr" else []
def own(t):
    k=t[0]
    if k=="var": return 12
    if k in("lam","app","force","delay","error"): return 4
    if k=="builtin": return 11
    if k=="case": return 5+len(t[2])
    if k=="constr": return 13+len(t[2])
    if k=="con":
        if t[1]=="data": h=t[2]; L=len(h)//2 if isinstance(h,str) else len(h); return 10+1+16+8*L
        return {"bool":11,"unit":10}.get(t[1],18)
def bits(t): return own(t)+sum(map(bits,kids(t)))
def st(t): return cnt.get(id(t),0)/n+sum(map(st,kids(t)))
def nm(t):
    k=t[0]; return k+(" "+str(t[1]) if k in("var","builtin") else " "+str(t[2]) if k=="lam" and len(t)>2 else "")
def go(t,d):
    if bits(t)<mn: return
    print("  "*d+f"{nm(t)}  {bits(t)}b {st(t):.1f}s"); [go(x,d+1) for x in kids(t)]
if __name__=="__main__":
    print(f, "real bits",bits(g["t"]),"steps",round(st(g["t"]),1)); 
    if mn<9999: go(g["t"],0)
