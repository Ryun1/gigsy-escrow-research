"""Every place each helper can be bound (byte padding of the empty strings moves with it)."""
import sys,itertools
sys.path[:0]=["../../lab","../auto"]
import uplc,cost
src=open(sys.argv[1]).read(); T=uplc.read(uplc.tokens(src))
def out(x):
    if isinstance(x,str): return x
    if x[0]=="APP": return "["+" ".join(map(out,x[1:]))+"]"
    return "("+" ".join(map(out,x))+")"
defs=[]; t=T
while isinstance(t,list) and t[0]=="APP" and len(t)==3 and isinstance(t[1],list) and t[1][0]=="\\" and len(t[1])==3: defs.append((t[1][1],t[2])); t=t[1][2]
core=t; print([d[0] for d in defs]); D=dict(defs)
def cnt(x,n): return (x==n) if isinstance(x,str) else sum(cnt(y,n) for y in x)
def wraps(x,n,d):
    """x with the binding of n put at each node that holds every use"""
    tot=cnt(x,n); r=[]
    def go(x,re):
        r.append(re(["APP",["\\",n,x],d]))
        if isinstance(x,str): return
        for i,y in enumerate(x):
            if not isinstance(y,str) and cnt(y,n)==tot and not(x[0]=="\\" and i<len(x)-1): go(y,lambda z,x=x,i=i,re=re: re(x[:i]+[z]+x[i+1:]))
    go(x,lambda z:z); return r
best=[]
for n in D:
    rest=[m for m in D if m!=n]
    for p in itertools.permutations(rest):
        def ok(p):
            for i,m in enumerate(p):
                if any(cnt(D[m],q) for q in p[i+1:]) : return False
            return True
        if not ok(p) or any(cnt(D[m],n) for m in rest) : continue
        if any(True for q in p if cnt(D[n],q)) and False: continue
        for c in wraps(core,n,D[n]):
            for m in reversed(p): c=["APP",["\\",m,c],D[m]]
            try: r=cost.score(uplc.parse(out(c)))
            except Exception: continue
            best.append((r["award"],r["bits"],n,p,out(c)))
best.sort(key=lambda x:x[:2]); print(len(best),"placements"); [print(b[:4]) for b in best[:4]]
if best: open("bindpos.src","w").write(best[0][4]+"\n")
