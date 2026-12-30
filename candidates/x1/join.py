"""census.py [award|refund] MAXBITS: every term over the in-scope context values, cheapest first, merged when it agrees on all contexts.
Prints the first (cheapest) term for each target fragment, and all values that are the same in every context."""
import sys, pickle, heapq, random, time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent)); import ctxs
from engine import D
from tx import C,I,B,L,value
gen_v=value(12345)
which="award"; MAX=int(sys.argv[1]); N=10
aw,rf=ctxs.load(12,3); pool=aw if which=="award" else rf; random.Random(5).shuffle(pool)
# at least a third with a start time, some with none
def lo(c): return c.v[1][0].v[1][7].v[1][0].v[1][0].v[0]==1
cs=[c for c in pool if lo(c)][:N//2]; cs+=[c for c in pool if not lo(c)][:N-len(cs)]
print(which,len(cs),"contexts,",sum(map(lo,cs)),"with a start")
def f(d): return d.v[1]
def roots(c):
    tx,red,pur=f(c); t=f(tx); own,opt=f(pur); dat=f(opt)[0]; r=f(red)
    i=[x for x in t[0].v if f(x)[0].key==own.key][0]; O=f(i)[1]
    e=dict(ins=t[0],txr=t[1:],red=red,more=f(c)[2:],own=own,opt=[opt],poster=f(dat)[0],dl=f(dat)[1:],range=t[7],sigs=t[8:],rd=t[9],rest=t[10:],tag=red.v[0],fields=r,res=[O],laddr=f(O)[0],money=f(O)[1:],nil=[])
    if r: e["w"]=r[0]; e["wtl"]=r[1:]
    return e
E=[]; G=[]
from tx import addr
for j,c in enumerate(cs):
    e=roots(c); w,V=e["w"],e["money"][0]; K_=[C(0),C(1)]; h=B(bytes([7])*32); X=e["money"][1]
    good=C(0,w,V,*K_); W=addr("thief") if w!=addr("thief") else addr("builder")
    bad=[C(0,W,V,*K_),C(0,w,gen_v,*K_),C(0,w,V,C(1,h),C(1)),C(0,w,V,C(2,I(7)),C(1)),C(0,w,V,C(2,C(1)),C(1)),C(0,w,V,C(0),C(0,h)),C(0,w,V,*e["money"][1:]),C(0,e["laddr"],V,*e["money"][1:]),C(0,w,V,C(2,C(0)),C(0,h))]
    for q,p in enumerate([good,*bad]):
        if q and j%5: continue
        E.append(dict(e,p=p,K=K_)); G.append(q==0)
# value -> hashable
def key(v):
    if v.__class__ is D: return v.key
    if v.__class__ is list: return ("l",*[x.key for x in v])
    return v
ND,NO=C(0),C(1)
def exp(e): return C(0,e["w"],e["money"][0],ND,NO)
T={"[NoDatum,None]":lambda e:[ND,NO],"[None]":lambda e:[NO],"None":lambda e:NO,"NoDatum":lambda e:ND,"[]":lambda e:[],"6":lambda e:6,"1":lambda e:1,"0":lambda e:0}
if which=="award": T|={"payment":exp,"payment fields":lambda e:f(exp(e)),"[V,ND,None]":lambda e:f(exp(e))[1:],"V":lambda e:e["money"][0]}
tk={tuple(key(g(e)) for e in E):n for n,g in T.items()}
seen={}; heap=[]; k=0
def push(b,s,vs):
    global k
    if b<=MAX: k+=1; heapq.heappush(heap,(b,k,s,vs))
for n in E[0]:
    if all(n in e for e in E): push(100 if n=="K" else 12,n,[e[n] for e in E])
push(18,"0",[0]*len(E)); push(18,"1",[1]*len(E))
def m(fn,vs):
    r=[]
    for v in vs:
        x=fn(v)
        if x is None: return None
        r.append(x)
    return r
isC=lambda v:v.__class__ is D and v.k=="C"; isl=lambda v:v.__class__ is list
U=[(19,"[head %s]",lambda v:v[0] if isl(v) and v else None),(19,"[tail %s]",lambda v:v[1:] if isl(v) and v else None),
 (16,"[first %s]",lambda v:v.v[1][0] if isC(v) and v.v[1] else None),(41,"(fields %s)",lambda v:v.v[1] if isC(v) else None),
 (40,"[open tail %s]",lambda v:v.v[1][1:] if isC(v) and v.v[1] else None),(37,"(tag %s)",lambda v:v.v[0] if isC(v) else None),
 (15,"[unList %s]",lambda v:v.v if v.__class__ is D and v.k=="L" else None),(15,"[listData %s]",lambda v:D("L",v) if isl(v) else None)]
lists=[];ints=[];datas=[]; t0=time.time(); const=0
def pair(b1,s1,v1,b2,s2,v2,kind):
    if kind=="c": push(19+b1+b2,f"[constrData {s1} {s2}]",[D("C",(a,x)) for a,x in zip(v1,v2)])
    elif kind=="m": push(23+b1+b2,f"[mkCons {s1} {s2}]",[[a,*x] for a,x in zip(v1,v2)])
    else:
        push(23+b1+b2,f"[dropList {s1} {s2}]",[x[a:] for a,x in zip(v1,v2)])
while heap and time.time()-t0<150:
    b,_,s,vs=heapq.heappop(heap); kk=tuple(map(key,vs))
    if kk in seen: continue
    seen[kk]=(b,s)
    if kk in tk: print(f"  {b:4d}  {tk[kk]:15s} = {s}",flush=True)
    elif len(set(kk))==1: const+=1; print(f"  {b:4d}  constant {str(vs[0])[:50]:50s} = {s}") if const<25 else None
    for c,nm,fn in U:
        if b+c<=MAX:
            r=m(fn,vs)
            if r is not None: push(b+c,nm%s,r)
    if all(isl(v) for v in vs):
        for x in ints: pair(*x,b,s,vs,"c"); pair(*x,b,s,vs,"d")
        for x in datas: pair(*x,b,s,vs,"m")
        lists.append((b,s,vs))
    elif all(v.__class__ is int for v in vs):
        if all(v>=0 for v in vs):
            for x in lists: pair(b,s,vs,*x,"c"); pair(b,s,vs,*x,"d")
            ints.append((b,s,vs))
    elif vs[0].__class__ is D:
        for x in lists: pair(b,s,vs,*x,"m")
        datas.append((b,s,vs))
print(len(seen),"values", "complete" if not heap else f"stopped at {heap[0][0]} bits")
gi=[i for i,g in enumerate(G) if g]; bi=[i for i,g in enumerate(G) if not g]; J={}
for kk,(b,s) in seen.items(): J.setdefault(tuple(kk[i] for i in gi),[]).append((b,s,kk))
hit=[]
for l in J.values():
    l.sort(key=lambda x:x[0]); l=l[:400]
    for i,x in enumerate(l):
        for y in l[:i]:
            n=sum(x[2][q]==y[2][q] for q in bi)
            if n==0: hit.append((x[0]+y[0],x[1],y[1]))
            elif n<=len(bi)//9 and x[0]+y[0]<110: hit.append((1000+x[0]+y[0],f"misses {n} of {len(bi)}: "+x[1],y[1]))
hit.sort()
for h in hit[:25]: print(h)
