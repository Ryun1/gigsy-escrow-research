"""pads.py FILE..: every legal order of the top lets, size only: bits before and after the $ pads."""
import sys, itertools; sys.path.insert(0,'lab'); import uplc
def peel(x):
    d=[]
    while x[0]=="APP" and len(x)==3 and isinstance(x[1],list) and x[1][0]=="\\" and len(x[1])==3 and x[1][1] in("open","value","first","walk","search"): d.append((x[1][1],x[2])); x=x[1][2]
    return d,x
def has(x,n): return x==n if isinstance(x,str) else any(has(y,n) for y in x)
for p in sys.argv[1:] if __name__=="__main__" else []:
    d,b=peel(uplc.read(uplc.tokens(open(p).read()))); D=dict(d); R={}
    for o in itertools.permutations(D):
        if any(has(D[n],m) and o.index(m)>o.index(n) for n in o for m in o if m!=n): continue
        x=b
        for n in reversed(o): x=["APP",["\\",n,x],D[n]]
        R[o]=uplc.bits(uplc.conv(x,[]))
    print(p,len(R),"orders",sorted(set(R.values())),min(R,key=R.get))
