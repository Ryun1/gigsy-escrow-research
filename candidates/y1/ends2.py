"""ends.py MAXBITS award|refund: the cheapest function that can end each branch, for every order of waiting arguments.
Every term up to MAXBITS bits is built from the variables in scope, builtins, lambdas, case and one use of the branch's own test T, then fed each
sequence of waiting arguments and compared with what the branch must decide, on hostile values. Writes out/ends2-{award,refund}.pkl."""
import sys, pickle, itertools, time
from pathlib import Path
H=Path(__file__).resolve().parent; MAX=int(sys.argv[1]); WHICH=sys.argv[2]; sys.setrecursionlimit(5000)
class Err(Exception): pass
class Data:
    def __init__(s,k,v=None): s.k=k; s.v=v
class Pair:
    def __init__(s,a,b): s.a=a; s.b=b
class Lst:
    __slots__=("t","x")
    def __init__(s,t,x): s.t=t; s.x=x           # t: 'd' data list, 'p' list of pairs
UNIT=Data("unit")
def lst(x):
    if x.__class__ is not Lst: raise Err
    return x
def it(x):
    if x.__class__ is not int: raise Err
    return x
def dt(x):
    if x.__class__ is not Data or x is UNIT: raise Err
    return x
def hd(x):
    if not lst(x).x: raise Err
    return x.x[0]
def tl(x):
    if not lst(x).x: raise Err
    return Lst(x.t,x.x[1:])
def ite(b,x,y):
    if b.__class__ is not bool: raise Err
    return x if b else y
def mk(h,t):
    lst(t)
    if t.t=="d": dt(h)
    elif h.__class__ is not Pair: raise Err
    return Lst(t.t,(h,)+t.x)
def cdata(n,l):
    it(n); lst(l)
    if l.t!="d": raise Err
    return Data("C",(n,l.x))
def chd(d,c,m,l,i,b): return {"C":c,"M":m,"L":l,"I":i,"B":b}[dt(d).k]
def pr(p):
    if p.__class__ is not Pair: raise Err
    return p
def unc(d):
    if dt(d).k!="C": raise Err
    return Pair(d.v[0],Lst("d",d.v[1]))
def key(d): return (d.k,d.v[0],tuple(map(key,d.v[1]))) if d.k=="C" else (d.k,d.v)
B={"headList":(15,1,hd),"tailList":(15,1,tl),"nullList":(15,1,lambda l:not lst(l).x),"dropList":(15,2,lambda n,l:Lst(lst(l).t,l.x[max(it(n),0):])),
 "ifThenElse":(15,3,ite),"chooseList":(19,3,lambda l,a,b:b if lst(l).x else a),"mkCons":(15,2,mk),"chooseData":(15,6,chd),
 "constrData":(11,2,cdata),"unConstrData":(11,1,unc),"equalsData":(11,2,lambda a,b:key(dt(a))==key(dt(b))),"equalsInteger":(11,2,lambda a,b:it(a)==it(b)),
 "lessThanInteger":(11,2,lambda a,b:it(a)<it(b)),"lessThanEqualsInteger":(11,2,lambda a,b:it(a)<=it(b)),"subtractInteger":(11,2,lambda a,b:it(a)-it(b)),
 "multiplyInteger":(11,2,lambda a,b:it(a)*it(b)),"sndPair":(19,1,lambda p:pr(p).b),"fstPair":(19,1,lambda p:pr(p).a)}
def curry(f,n,xs=()):
    def g(a): return f(*xs,a) if n==1 else curry(f,n-1,(*xs,a))
    return g
CB={k:curry(f,n) for k,(b,n,f) in B.items()}
def ap(f,a):
    if f.__class__ in(Data,Pair,Lst,int,bool): raise Err
    return f(a)
def run(t,G,e):
    k=t[0]
    if k=="g": return G[t[1]]
    if k=="l": return e[-1-t[1]]
    if k=="b": return CB[t[1]]
    if k=="c": return t[1]
    if k=="lam": return lambda a:run(t[1],G,(*e,a))
    if k=="app": f=run(t[1],G,e); return ap(f,run(t[2],G,e))
    if k=="case":
        s=run(t[1],G,e); b=t[2]; c=s.__class__
        if c is bool or c is int:
            if (c is bool and len(b)>2) or s<0 or s>=len(b): raise Err
            return run(b[int(s)],G,e)
        if c is Lst:
            if s.x: return ap(ap(run(b[0],G,e),s.x[0]),Lst(s.t,s.x[1:]))
            if len(b)<2: raise Err
            return run(b[1],G,e)
        if s is UNIT and len(b)==1: return run(b[0],G,e)
        if c is Pair and len(b)==1: return ap(ap(run(b[0],G,e),s.a),s.b)
        raise Err
    raise Err
def show(t,d=0):
    k=t[0]
    if k=="g": return t[1]
    if k=="l": return f"x{d-1-t[1]}"
    if k=="b": return "#"+t[1]
    if k=="c": return "unit" if t[1] is UNIT else str(t[1]).lower()
    if k=="err": return "error"
    if k=="lam": return f"(\\ x{d} {show(t[1],d+1)})"
    if k=="app": return f"[{show(t[1],d)} {show(t[2],d)}]"
    return "(case "+" ".join(show(x,d) for x in (t[1],*t[2]))+")"
GL=["tag","fields","rest","nil"]; memo={}
CONST=[(11,("c",True)),(11,("c",False)),(10,("c",UNIT)),(18,("c",0)),(18,("c",1))]
ARG0=[("g","tag"),("g","fields"),("g","rest"),("g","nil"),("g","T")]
def gen(n,k,u):
    """terms of exactly n bits with k binders around them and u uses of T (counted as 1 bit here, taken off later)"""
    m=memo.get((n,k,u))
    if m is not None: return m
    o=[]
    if u==0:
        if n==12: o+=[("g",x) for x in GL]+[("l",i) for i in range(k)]
        o+=[("b",x) for x,(b,_,_) in B.items() if b==n]; o+=[c for b,c in CONST if b==n]
        if n==4: o.append(("err",))
    elif n==1: o.append(("g","T"))
    if n>4 and k<5: o+=[("lam",x) for x in gen(n-4,k+1,u)]
    for a in range(1,n-4):
        for ua in range(u+1):
            f=[p for p in gen(a,k,ua) if p[0] not in("c","err","lam","g")]
            x=[q for q in gen(n-4-a,k,u-ua) if q[0]!="err"] if f else []
            if x: o+=[("app",p,q) for p in f for q in x]
    for s in range(1,n-9):
        for us in range(u+1):
            S=[p for p in gen(s,k,us) if p[0] not in("b","c","err","lam")]
            if not S: continue
            r=n-s
            if r>6: o+=[("case",p,(q,)) for p in S for q in gen(r-6,k,u-us)]
            for x in range(4,r-10):
                for ux in range(u-us+1):
                    l=gen(x,k,ux); m2=gen(r-7-x,k,u-us-ux) if l else []
                    if m2: o+=[("case",p,(q,z)) for p in S for q in l for z in m2 if not(q[0]=="err"==z[0])]
    memo[n,k,u]=o; return o
ACC={"E1":lambda v:v is True or v.__class__ is int and v==1 or v.__class__ is Lst and not v.x,
     "E0":lambda v:v is False or v.__class__ is int and v==0 or v is UNIT,"EU":lambda v:v is UNIT}
d1=Data("B",b"x"); RNG=Data("C",(0,(Data("C",(0,())),Data("C",(0,()))))); W=Data("C",(0,(d1,))); L=lambda *x:Lst("d",x); PR=Pair(RNG,W); PL=lambda *x:Lst("p",x)
def vecs():
    v=[]
    for T,tag,ex,rs in itertools.product((False,True),(0,1,2,5),((),(d1,),(W,d1)),((),(PR,),(PR,PR))):
        a=WHICH=="award"
        v.append(dict(T=T,tag=tag,extra=L(*ex),fields=L(W,*ex) if a else L(*ex),rest=PL(*rs),M=PL(PR,*rs),h=PR,unit=UNIT,fn=(lambda a:ap(0,a)),false=False,range=RNG,cons=L(RNG),nil=L(),one=L(Data("C",(1,()))),
            ok=(T is False,tag==(0 if a else 1),not ex,not rs or not a)))
    return sorted(v,key=lambda x:not all(x["ok"]))
V=vecs()
def want(v,mode):
    a,b,c,d=v["ok"]
    if WHICH=="award":
        if "k" in mode and not b or "x" in mode and b and not c: return None
        return a and b and c and d
    if mode=="f": return a and b if c else None
    return a and c if b else None
POOL=["range","tag","fields","nil","unit","fn","false"]
def seqs():
    for m in(None,"rest","M","h+rest"):
        for r in range(3):
            for w in itertools.product(POOL,repeat=r):
                for p in range(len(w)+1) if m else (0,):
                    s=list(w[:p])+(m.split("+") if m else [])+list(w[p:])
                    for n in range(4): yield tuple(s)+("nil",)*n
SEQ=sorted(set(seqs()))
if WHICH=="award": TR=[("extra",)+s for s in SEQ]+[("-",)+s for s in SEQ]        # '-': extra is bound and lives in the payment's datum
else: TR=[("nil","one","cons")+s for s in SEQ]+[("nil",)+s for s in SEQ]+[("nil","one")+s for s in SEQ]
trie={}
for s in TR:
    n=trie
    for a in s: n=n.setdefault(a,{})
    n["$"]=s
MODES=("k","t","kx","tx") if WHICH=="award" else ("f","t")
best={}; good=[v for v in V if all(v["ok"])]
def test(t,s,E,mode):
    for v in V:
        w=want(v,mode)
        if w is None: continue
        try:
            r=run(t,v,())
            for a in s:
                if a!="-": r=ap(r,v[a])
            r=ACC[E](r)
        except Err: r=False
        if r!=w: return False
    return True
def walk(t,b):
    try: r=run(t,good[0],())
    except Err: return
    st=[(trie,r)]
    while st:
        n,r=st.pop()
        for a,m in n.items():
            if a=="$":
                for E in ACC:
                    if ACC[E](r):
                        for mode in MODES:
                            if WHICH=="award" and ("x" in mode)!=(m[0]=="-"): continue
                            kk=(m,E,mode)
                            if kk not in best and test(t,m,E,mode): best[kk]=(b,show(t))
            elif a=="-": st.append((m,r))
            else:
                try: st.append((m,ap(r,good[0][a])))
                except Err: pass
if __name__=="__main__":
    t0=time.time()
    for b in range(5,MAX+2):
        ts=gen(b,0,1)
        for t in ts: walk(t,b-1)
        print(b-1,len(ts),len(best),round(time.time()-t0),flush=True)
        pickle.dump(best,open(H/f"out/ends2-{WHICH}.pkl","wb"))
