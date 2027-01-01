"""Targeted transactions against counter-A and the reference; names the step each refusal dies at. Own small CEK machine + lab/r2/engine.py."""
import sys, re, random
from pathlib import Path
HERE=Path(__file__).resolve().parent; sys.path.insert(0,str(HERE))
from attack import *
import uplc, tohex
from uplc import FORCES, ARITY
src=(HERE.parent/"counter-A.src").read_text(); hx=(HERE.parent/"counter-A.hex").read_text().strip()
assert tohex.tohex(src)==hx, "hex is not this source"
print("source encodes to the hex; aiken's encoder:", hx.endswith(uplc.encode(uplc.parse(src))) or uplc.encode(uplc.parse(src))[:40])
class Die(Exception): pass
def sh(v):
    if isinstance(v,D): s=repr(v); return "Data "+(s[:70]+".." if len(s)>70 else s)
    if isinstance(v,list): return f"list of {len(v)}"
    if isinstance(v,tuple) and v[0]=="lam": return f"function \\{v[3]}"
    if isinstance(v,tuple) and v[0]=="bi": return f"builtin {v[1]} waiting with {len(v[3])} args"
    if isinstance(v,tuple): return "pair"
    return repr(v)
def bi(n,a):
    x=a[0]; t=lambda v,k:isinstance(v,D) and v.k==k
    def no(): raise Die(f"{n} gets "+", ".join(map(sh,a)))
    if n in("headList","tailList"):
        if not isinstance(x,list) or not x: no()
        return x[0] if n=="headList" else x[1:]
    if n=="dropList":
        if type(x) is not int or not isinstance(a[1],list): no()
        return a[1][x:]
    if n=="unConstrData": return ("pair",x.v[0],list(x.v[1])) if t(x,"C") else no()
    if n=="unListData": return list(x.v) if t(x,"L") else no()
    if n=="unMapData": return [("pair",p,q) for p,q in x.v] if t(x,"M") else no()
    if n=="unIData": return x.v if t(x,"I") else no()
    if n=="subtractInteger":
        if type(x) is not int or type(a[1]) is not int: no()
        return x-a[1]
    if n=="equalsData":
        if not all(isinstance(v,D) for v in a): no()
        return x==a[1]
    if n=="chooseList":
        if not isinstance(x,list): no()
        return a[2] if x else a[1]
    raise SystemExit(n)
def ap(f,x):
    if isinstance(f,tuple) and f[0]=="lam": return ev(f[1],(x,f[2]))
    if isinstance(f,tuple) and f[0]=="bi" and f[2]==0:
        a=[*f[3],x]; return bi(f[1],a) if len(a)==ARITY[f[1]] else ("bi",f[1],0,a)
    raise Die(f"applying {sh(f)} to {sh(x)}")
def ev(t,e):
    k=t[0]
    if k=="var":
        for _ in range(t[1]): e=e[1]
        return e[0]
    if k=="lam": return ("lam",t[1],e,t[2])
    if k=="app": f=ev(t[1],e); return ap(f,ev(t[2],e))
    if k=="builtin": return ("bi",t[1],FORCES.get(t[1],0),[])
    if k=="force": v=ev(t[1],e); assert v[0]=="bi" and v[2]>0; return ("bi",v[1],v[2]-1,v[3])
    if k=="con": return t[2]
    if k=="error": raise Die("the error term")
    s=ev(t[1],e); b=t[2]; args=[]
    if s is True or s is False: i=int(s)
    elif type(s) is int: i=s
    elif isinstance(s,list): i,args=(0,[s[0],s[1:]]) if s else (1,[])
    elif isinstance(s,tuple) and s[0]=="pair": i,args=0,[s[1],s[2]]
    else: raise Die(f"case on {sh(s)}")
    if not 0<=i<len(b): raise Die(f"case on {sh(s)} with {len(b)} branch(es)")
    v=ev(b[i],e)
    for a in args: v=ap(v,a)
    return v
T_=uplc.parse(src)
def mine(c):
    try: v=ap(ev(T_,None),c)
    except Die as x: return 0,str(x)
    return (1,"unit") if v==() else (0,"result "+sh(v))
REF=Program(T/"counter/ours.hex"); OUR=Program(HERE.parent/"counter-A.hex")
out_f=open(HERE/"cases.txt","w"); bad=0; tot=[0,0]; ratio=0
def go(name,c,want=None,show=True):
    global bad,ratio
    a,m1,u1=ans(REF,c); b,m2,u2=ans(OUR,c); m,why=mine(c); tot[a==1]+=1
    if a and b: ratio=max(ratio,m2/m1,u2/u1)
    ok=(a==b==m) and want in(None,a)
    if not ok: bad+=1
    out_f.write(f"counter {a} {cbor(c).hex()}\n")
    if show or not ok: print(("" if ok else "!!!! ")+f"{name}: reference {a}, ours {b}, trace {m}: {why}")
own=scr(OWN,SK("s")); v=val(5*10**6,[(P1,b"token",3),(P2,b"",7)]); me=ref(100); d=I(5)
O=lambda a=own,vv=v,dd=C(2,I(6)),r=NO:out(a,vv,dd,r)
def spend(outs,dat=some(d),red=I(0),inn=None,od=C(2,d),**k): return ctx(C(1,me,dat),red,[(me,inn or out(own,v,od))]+k.pop("more",[]),outs,**k)
alien=out(scr(OWN),v,C(2,I(6))); far=out(key("zz"),val(2*10**6),C(0))
def main():
    go("plain",spend([O()]),1)
    go("no output to the address",spend([alien,far]),0); go("no outputs match, one odd",spend([far]),0)
    go("match only at the end",spend([alien,far,O()]),1); go("match only first",spend([O(),alien,far]),1)
    W=dict(R=O(),V=O(vv=val(5*10**6)),N=O(dd=C(2,I(7))),H=O(dd=C(1,B(h32("x")))),Z=O(dd=C(0)))
    for n in (2,3):
        for p in itertools.product("RVNHZ" if n==2 else "RVN",repeat=n):
            go("matches "+"".join(p),spend([W[x] for x in p]),0,n==2)
            go("matches apart "+"".join(p),spend([y for x in p for y in (far,W[x])]+[alien]),0,False)
    for n,x in dict(datumhash=C(1,B(h32("n"))),none=C(0),inrecord=C(2,C(0,I(6))),inrecord2=C(2,C(2,I(6))),inlist=C(2,L([I(6)])),inmap=C(2,M([(I(6),I(6))])),bytes_=C(2,B(b"\6")),same=C(2,I(5)),less=C(2,I(4)),two=C(2,I(7)),neg=C(2,I(-6)),wrap=C(2,I(6+(1<<64)))).items(): go("new datum "+n,spend([O(dd=x)]),0)
    go("value less",spend([O(vv=val(5*10**6-1,[(P1,b"token",3),(P2,b"",7)]))]),0); go("value more",spend([O(vv=val(5*10**6+1,[(P1,b"token",3),(P2,b"",7)]))]),0)
    go("token gone",spend([O(vv=val(5*10**6,[(P1,b"token",3)]))]),0); go("token added",spend([O(vv=val(5*10**6,[(P1,b"token",3),(P2,b"",7),(P3,b"",1)]))]),0)
    for n,a in dict(nostake=scr(OWN),otherstake=scr(OWN,SK("t")),scriptstake=scr(OWN,SS("s")),pointer=scr(OWN,PT(5,1,0)),keyaddr=C(0,C(0,B(OWN)),SK("s").v[1][0] and SK("s"))).items(): go("sent to "+n,spend([O(a=a)]),0)
    go("no datum",spend([O()],dat=NO,od=C(0)),0); go("no datum, hash not shown",spend([O()],dat=NO,od=C(1,B(h32("lost")))),0)
    for n,x in dict(record=C(0,I(5)),list_=L([I(5)]),bytes_=B(b"\5"),map_=M([(I(5),I(5))])).items(): go("own datum "+n,spend([O()],dat=some(x),od=C(2,x)),0)
    go("own datum by hash",spend([O()],od=C(1,B(hashlib.blake2b(cbor(d),digest_size=32).digest())),dats=[(B(hashlib.blake2b(cbor(d),digest_size=32).digest()),d)]),1)
    for i,x in enumerate(XR): go(f"second redeemer {i}",spend([O()],reds=[x]),0)
    go("three redeemers",spend([O()],reds=XR[:2]),0)
    lock=(ref(150,7),out(own,v,C(2,d))); go("two locks, one output",spend([O()],more=[lock],reds=[(C(1,ref(150,7)),I(0))]),0); go("two locks, two outputs",spend([O(),O()],more=[lock],reds=[(C(1,ref(150,7)),I(0))]),0)
    c0=C(1,me,some(d))
    for i,x in enumerate(REDS([(me,O())],[O()],d,c0)+[C(1,me,some(d)),C(0,me,some(d)),C(0,own,v,C(2,I(6)),NO)]):
        go(f"redeemer {i}",spend([O()],red=x),1,False); go(f"redeemer {i} wrong tx",spend([O(dd=C(2,d))],red=x),0,False)
    for n in BIG+[-(1<<64)-1,-3,(1<<256)-1]:
        i=I(n); go(f"count {n}",spend([O(dd=C(2,I(n+1)))],dat=some(i),od=C(2,i)),1,False)
        for k in (0,-1,2,1+(1<<63),1+(1<<64),1-(1<<64),1+(1<<128)): go(f"count {n} +{k}",spend([O(dd=C(2,I(n+k)))],dat=some(i),od=C(2,i)),0,False)
    # what only uses other than spending can offer: a coin already at the script, a perfect next output, and the info as near to a spend as the ledger lets it be
    gid=lambda i:C(0,B(OWN),I(i))
    near=OTHER+[(C(0,B(h28("p"))),dict(mint=M([(B(h28("p")),M([(B(b""),I(1))]))]))),
      (C(5,I(0),C(0,I(0),C(1,B(OWN)),C(1,some(gid(0)),C(0,I(10),I(0))))),dict(props=L([C(0,I(0),C(1,B(OWN)),C(1,some(gid(0)),C(0,I(10),I(0))))]))),
      (C(5,I(0),C(0,I(5),C(1,B(OWN)),C(6))),dict(props=L([C(0,I(5),C(1,B(OWN)),C(6))])))]
    for i,(info,k) in enumerate(near):
        for ins in ([],[(ref(1),out(own,v,C(2,d)))]):
            for outs in ([O()],[far],[O(),O()]): go(f"other use {i} {info!r}"[:80],ctx(info,c0,list(ins),outs,**k),0,ins==[] and len(outs)==1 and outs[0] is not far)
    # wrong refusals
    many=val(5*10**6,[(bytes([p])*28,bytes([n])*32,(1<<63)-1) for p in range(1,13) for n in range(8)]); inn=out(own,many,C(2,d),some(B(P3)))
    go("96 tokens, both with reference scripts",spend([alien,O(vv=many,r=some(B(P1)))],inn=inn),1)
    odd=[out(a,vv,dd,r) for a in NEAR if a!=own for vv in (val(10**6),v,many) for dd in ODAT(d)[:4] for r in (NO,some(B(OWN)))]
    odd=[o for o in odd if o.v[1][0]!=own]; random.Random(1).shuffle(odd)
    for n in (1,5,40): go(f"{n} odd outputs before and after",spend(odd[:n]+[O()]+odd[n:2*n]),1)
    for a in ME[5:7]+[scr(OWN,SS("s")),scr(OWN,PT(5,1,0)),scr(OWN,PT(1<<63,1<<40,0))]: go(f"address {a!r}"[:70],spend([O(a=a)],inn=out(a,v,C(2,d))),1,False)
    ex=[(ref(k,j),out(key("mk"),val(10**7),C(1,B(h32("q"))))) for k in (1,99,100,101,250) for j in (0,1,2) if (k,j)!=(100,0)]
    go("14 other inputs, one own neighbour",spend([O()],more=ex),1)
    go("own coin last",spend([O()],more=[e for e in ex if e[0].v[1][0].v[0]<100],extra=1),1)
    go("everything harmless at once",spend([far,O(),alien],more=ex,refins=[(ref(77),out(own,v,C(2,d)))],mint=M([(B(P1),M([(B(b"token"),I(1))]))]),wd=M([(C(0,B(h28("mk"))),I(5))]),certs=L([C(7,B(h28("p")),B(h32("v")))]),sig=[h28("mk")]),1)
    r=random.Random("trace red 2"); 
    for i in range(4000): go(f"random {i}",count(r),None,False)
    print(f"{tot[1]} allowed, {tot[0]} refused by the reference; {bad} DIFFERENCES; ours at most {ratio:.2f}x the reference's cpu or memory")
main()
