"""Exact additive pricing of the whole cross product. cost(o) = sum over subsets S of the changed options of term(S) (inclusion-exclusion from the anchor,
order <= ORD, checked on random products), then every combination is summed with numpy. usage: price.py tables | sweep"""
import sys, itertools, random, pickle, time; sys.path.insert(0,'candidates/n2-product')
import gen2 as gen
from gen2 import OPT, BASE, valid, BAD
K=list(OPT); ORD=4; F='candidates/n2-product/tables2.pkl'
def ok(ch): # no forbidden pair inside the change set
    o=dict(ch); return not any(all(o.get(k)==v for k,v in b.items()) for b in BAD)
def summ(T,ch,r):
    a=b=0
    for i in range(r+1):
        for U in itertools.combinations(ch,i):
            q=T.get(U)
            if q: a+=q[0]; b+=q[1]
    return a,b
def tables(limit=280):
    t0=time.time(); T={():gen.price(BASE)}; ch=[(k,v) for k in K for v in OPT[k] if v!=BASE[k]]
    done=0
    for r in range(1,ORD+1):
        nz=0; prev=set(T)
        for S in itertools.combinations(ch,r):
            if len({k for k,_ in S})<r: continue
            if not ok(S): continue
            # a term of order r>=3 can only be non-zero when enough of its sub-terms are: order 4 needs 3 non-zero sub-terms; all triples are tried
            if r>=4 and sum(p in T for p in itertools.combinations(S,2))+sum(p in T for p in itertools.combinations(S,3))<3: continue
            if time.time()-t0>limit: print("time limit at order",r); break
            p=gen.price(dict(BASE,**dict(S)))
            if p is None: print("no run",S); continue
            b=summ(T,S,r-1); q=(p[0]-b[0],p[1]-b[1]); done+=1
            if abs(q[0])>1e-6 or abs(q[1])>1e-6: T[S]=q; nz+=1
        print("order",r,"terms",nz,"evals",done,round(time.time()-t0),"s",flush=True)
    pickle.dump(T,open(F,'wb')); return T
def fast(T,o):
    ch=[(k,o[k]) for k in K if o[k]!=BASE[k]]
    return summ(T,ch,ORD)
def verify(T,n,seed=1):
    R=random.Random(seed); bad=0; m=0; worst=0
    while m<n:
        o={k:R.choice(v) for k,v in OPT.items()}
        if not valid(o): continue
        m+=1; p=gen.price(o); f=fast(T,o); d=max(abs(p[0]-f[0]),abs(p[1]-f[1])); worst=max(worst,d)
        if d>1e-6: bad+=1; bad<4 and print("MISMATCH",p,f,{k:v for k,v in o.items() if v!=BASE[k]})
    print("verified",n,"random products, mismatches",bad,"worst",worst)
if __name__=="__main__":
    T=tables(); verify(T,1500)
