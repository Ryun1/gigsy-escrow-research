"""mine.py FILE.src..: the most any helper of up to 3 parameters (numbers, builtins, functions or values) could save in bits in these programs, by comparing every pair of subterms.
A helper is `[(\\ h PROGRAM) (\\ x1..xk PATTERN)]`: 8 + 4k + pattern (12 a parameter used); a call is 12 + 4k + its arguments. Names from outside the pattern count as parameters (so a helper defined deeper, where they're in sight, is allowed for by --free: they then cost 12 inside and nothing outside).
Bits only: a call also costs 2k + 1 steps or more, and whether the arguments may be evaluated first isn't looked at. So a bound, not a program."""
import sys; from pathlib import Path; sys.setrecursionlimit(100000)
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/"lab")]
import uplc
free="--free" in sys.argv; fs=[a for a in sys.argv[1:] if a[0]!="-"]
def conv(t,d=0):
    """tuples with bound variables as ('v', level from the term's root) made relative later"""
    k=t[0]
    if k=="var": return ("var",t[1])
    if k=="lam": return ("lam",conv(t[1]))
    if k=="app": return ("app",conv(t[1]),conv(t[2]))
    if k in("force","delay"): return (k,conv(t[1]))
    if k=="case": return ("case",conv(t[1]),*[conv(b) for b in t[2]])
    if k=="constr": return ("constr"+str(t[1]),*[conv(b) for b in t[2]])
    return ("leaf",str(t))
def sz(t,C={}):
    if t in C: return C[t]
    k=t[0]; r=12 if k in("var","hole") else {"lam":4,"app":4,"force":4,"delay":4}.get(k); 
    if k=="case": r=4+len(t)-2+1+sum(sz(x) for x in t[1:])
    elif k[:6]=="constr": r=12+len(t)-1+1+sum(sz(x) for x in t[1:])
    elif k=="leaf":
        s=t[1]; r=4 if "error" in s else 11 if "builtin" in s or "bool" in s else 10 if "unit" in s else 21 if "'nil'" in s else 18 if "'int'" in s else 22
    elif k in("lam","app","force","delay"): r+=sum(sz(x) for x in t[1:])
    C[t]=r; return r
def subs(t):
    yield t
    if t[0] not in("leaf","var","hole"):
        for x in t[1:]: yield from subs(x)
def fv(t,d=0):
    if t[0]=="var": return {t[1]-d} if t[1]>=d else set()
    if t[0]=="leaf" or t[0]=="hole": return set()
    return set().union(*[fv(x,d+(t[0]=="lam")) for x in t[1:]])
class No(Exception): pass
def au(a,b,d,H):
    """the most special pattern both are instances of; holes: closed at depth d only when they use no name bound inside the pattern"""
    if a==b and a[0]=="leaf": return a
    if a[0]=="var" and b[0]=="var" and a[1]==b[1] and a[1]<d: return a
    if a[0]==b[0] and len(a)==len(b) and a[0] not in("var","leaf"):
        S=dict(H)
        try: r=(a[0],*[au(x,y,d+(a[0]=="lam"),H) for x,y in zip(a[1:],b[1:])]); 
        except No: H.clear(); H.update(S); r=None
        if r: return r
    if any(i<d for i in fv(a)|fv(b)): raise No
    k=(shift(a,d),shift(b,d)); H.setdefault(k,len(H)); return ("hole",H[k])
def shift(t,n,d=0):
    if t[0]=="var": return ("var",t[1]-n) if t[1]>=d else t
    if t[0]=="leaf": return t
    return (t[0],*[shift(x,n,d+(t[0]=="lam")) for x in t[1:]])
def holes(p):
    if p[0]=="hole": return 1
    return 0 if p[0] in("leaf","var") else sum(holes(x) for x in p[1:])
def match(p,t,d,M):
    if p[0]=="hole":
        if any(i<d for i in fv(t)): return False
        t=shift(t,d); return M.setdefault(p[1],t)==t
    if p[0]!=t[0] or len(p)!=len(t): return False
    if p[0] in("leaf","var"): return p==t
    return all(match(x,y,d+(p[0]=="lam"),M) for x,y in zip(p[1:],t[1:]))
def show(p):
    k=p[0]
    if k=="hole": return "?"+str(p[1])
    if k=="var": return "."+str(p[1])
    if k=="leaf": 
        import re; return re.sub(r"[(),']","",p[1]).replace("builtin ","#").replace("con ","")
    return "("+k+" "+" ".join(show(x) for x in p[1:])+")"
for f in fs:
    t=conv(uplc.parse(open(f).read())); S=[s for s in subs(t) if sz(s)>=30]; best={}
    for i in range(len(S)):
        for j in range(i):
            H={}
            try: p=au(S[i],S[j],0,H)
            except No: continue
            if p[0]=="hole" or p in best: continue
            u={h[1] for h in subs(p) if h[0]=="hole"}
            nf=len([1 for (a,b),h in H.items() if h in u and free and a==b and a[0]=="var"]); k=len(u)-nf
            if k>3: continue
            tot=0; n=0
            for s in S:
                M={}
                if match(p,s,0,M): g=sz(s)-12-4*k-sum(sz(M[h]) for h in u)+12*nf; n+=g>0; tot+=max(g,0)
            best[p]=(tot-(8+4*k+sz(p)),n,k)
    top=sorted(best.items(),key=lambda x:-x[1][0])[:3]; print(Path(f).name,uplc.bits(uplc.parse(open(f).read()))); [print(f"   {g:4} bits, {n} uses, {k} parameters: {show(p)[:170]}") for p,(g,n,k) in top]
