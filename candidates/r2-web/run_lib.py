import sys,time,pickle
from lib import *
def lets_of(t):
    out=[]
    for p,s,sc in positions(t):
        if s[0]=="app" and s[1][0]=="lam": out.append((s[1][1],bits(s[2]),count(s[1][2],s[1][1])))
    return out
if __name__=="__main__":
    f=sys.argv[1]; t=name(uplc.parse(open(f).read())); print(score(t)); L=lets_of(t); print(L)
    T0=time.time(); best=score(t)[0]
    import itertools
    small=[x for x,b,n in L[:4]]
    seeds=[]
    for r in range(len(small)+1):
        for w in itertools.combinations(small,r):
            u=inline_lets(t,set(w)); s=score(u)
            if s: seeds.append((s,u,len(w))); print(len(w),[small.index(x) for x in w],s)
    beam=[(s[0],u) for s,u,_ in seeds]; seen=set()
    for depth in range(int(sys.argv[2])):
        cand={}
        for sc0,u in beam:
            for gain,Tm,n,ms in abstractions(u,lo=-25):
                for w in realise(u,Tm,n,ms):
                    k=key(w)
                    if k in seen: continue
                    seen.add(k); s=score(w)
                    if s: 
                        cand[k]=(s[0],w,s)
                        if s[0]<best-.01: best=s[0]; print('BEST',s,gain); open('lib-best.uplc','w').write(show(w))
        beam=[(a,b) for a,b,_ in sorted(cand.values(),key=lambda x:x[0])[:int(sys.argv[3])]]
        print('depth',depth,len(cand),round(time.time()-T0),[round(x[0]) for x in beam[:8]],flush=True)
        if time.time()-T0>float(sys.argv[4]): break
