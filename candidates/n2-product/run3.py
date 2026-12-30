"""tables -> verify -> C sweep of the full product -> placement of the lets (padding) -> report. usage: run.py [--tables]"""
import sys, subprocess, pickle, itertools, os; sys.path.insert(0,'candidates/n2-product')
import gen3 as gen, price3 as price, uplc
from gen3 import OPT, BASE, BAD
K=price.K; H='candidates/n2-product/'
def sweep(T):
    cn={}
    for S in T:
        if len(S)>1:
            for k,_ in S: cn[k]=cn.get(k,0)+1
    D=sorted(K,key=lambda k:-cn.get(k,0)); di={k:i for i,k in enumerate(D)}
    # the anchor's own value must carry the terms too: only changed values appear in terms, so nothing to do for it
    L=[str(len(D)),' '.join(str(len(OPT[k])) for k in D),' '.join(map(str,T[()]))]
    f=lambda S:sorted((di[k],OPT[k].index(v)) for k,v in S)
    ts=[(f(S),q) for S,q in T.items() if S]; L.append(str(len(ts)))
    L+=[f"{len(s)} "+' '.join(f"{a} {b}" for a,b in s)+f" {q[0]} {q[1]:.9f}" for s,q in ts]
    L.append(str(len(BAD))); L+=[f"{len(b)} "+' '.join(f"{a} {c}" for a,c in f(b.items())) for b in BAD]
    out=subprocess.run([H+'sweep'],input='\n'.join(L),capture_output=True,text=True).stdout.split('\n')
    dec=lambda w:{k:OPT[k][int(i)] for k,i in zip(D,w)}
    n=int(float(out[0].split()[1])); B=[];Tt=[]
    for l in out[1:]:
        w=l.split()
        if w: (B if w[0]=='B' else Tt).append((int(w[1]),float(w[2]),dec(w[3:])))
    return n,B,Tt
def placements(o,want=1):
    """best real bits over the scopes of every helper let; stops when the padding reaches its minimum"""
    lets,sc,_=gen.parts(o); names=[n for n,_,_ in lets]; dep={n:[x for x in d if x in names] for n,_,d in lets}; best=None
    top=len(sc)-1
    for lv in itertools.product(range(top+1),repeat=2):
        for order in itertools.permutations(names):
            if any(order.index(x)>order.index(n) for n in names for x in dep[n]): continue
            # helpers used early stay outside; only ada and find move
            pl=[(n,lv[0] if n=="lov" else lv[1] if n=="find" else 0) for n in order]
            s=gen.text(o,sorted(pl,key=lambda x:x[1]))
            try: t=uplc.parse(s)
            except NameError: continue
            b=uplc.bits(t); p=gen.firstpad(t)
            if best is None or b<best[0]: best=(b,p,s)
            if p<=want: return best
    return best
desc=lambda o:' '.join(f"{k}={v}" for k,v in o.items() if v!=OPT[k][0])
if __name__=="__main__":
    if '--tables' in sys.argv: T=price.tables(); price.verify(T,1000)
    T=pickle.load(open(price.F,'rb')); n,B,Tt=sweep(T)
    print("combinations covered",n)
    print("best per byte count (bits with best padding, run time)"); by={}
    for b,r,o in B:
        y=b//8+3
        if y not in by or r<by[y][1]: by[y]=(b,r,o)
    for y in sorted(by): b,r,o=by[y]; print(y,b,round(r,1),"award",round(44*y+r,1),desc(o)) if y<=236 else None
    print("Pareto front"); m=1e18
    for b,r,o in sorted(B,key=lambda x:x[0]):
        if r<m-1e-6: m=r; print(b,round(r,1),round(44*(b//8+3)+r,1),desc(o))
    pickle.dump((n,B,Tt),open(H+'sweep3.pkl','wb'))
    print("top"); 
    for b,r,o in Tt[:25]: print(round(44*(b//8+3)+r,1),b,round(r,1),desc(o))
