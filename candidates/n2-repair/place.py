"""place.py FILE: put each top let at any depth of the spine (bodies of lambdas dominating its uses), any order; report smallest sizes and prices."""
import sys, itertools; sys.path[:0]=['lab','candidates/n2-repair']; import uplc, cost
from pads import peel, has
def bodies(x,path=()):
    """paths to every lambda body outside loops"""
    if isinstance(x,str): return
    if x and x[0]=="\\":
        yield path+(len(x)-1,)
        yield from bodies(x[-1],path+(len(x)-1,)); return
    for i,y in enumerate(x):
        if i and not isinstance(y,str): yield from bodies(y,path+(i,))
def get(x,p):
    for i in p: x=x[i]
    return x
def put(x,p,f):
    if not p: return f(x)
    y=list(x); y[p[0]]=put(x[p[0]],p[1:],f); return y
def uses(x,n,path=()):
    if isinstance(x,str): 
        if x==n: yield path
        return
    for i,y in enumerate(x): yield from uses(y,n,path+(i,))
def main(f,lim):
    d,b=peel(uplc.read(uplc.tokens(open(f).read()))); D=dict(d); res={}
    # base order then move one or two lets deeper
    for o in itertools.permutations(D):
        if any(has(D[n],m) and o.index(m)>o.index(n) for n in o for m in o if m!=n): continue
        for mv in ("value","first",None):
            if mv and any(has(D[n],mv) for n in D if n!=mv): continue
            if mv and o[-1]!=mv: continue
            rest=[n for n in o if n!=mv]
            opts=[None]
            if mv:
                us=list(uses(b,mv)); opts=[p for p in bodies(b) if all(u[:len(p)]==p for u in us)]
            for p in opts:
                x=b if p is None else put(b,p,lambda y:["APP",["\\",mv,y],D[mv]])
                for n in reversed(rest): x=["APP",["\\",n,x],D[n]]
                t=uplc.conv(x,[]); k=uplc.bits(t); 
                if k<=lim: res.setdefault((k,mv,p and len(p)),t)
    out=[]
    for k,t in sorted(res.items(),key=lambda z:(z[0][0],str(z[0]))):
        r=cost.score(t); out.append((r['award'],k,r['bytes'],r['award']-44*r['bytes'],t))
    out.sort(key=lambda z:z[0])
    for a in out[:6]: print(a[:4])
    return out
if __name__=="__main__":
    for f in sys.argv[2:]: print(f); main(f,int(sys.argv[1]))
