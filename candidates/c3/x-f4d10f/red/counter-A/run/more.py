# ---- new groups
ALLC=CERTS+[C(0,C(1,B(OWN)),some(I(2000000))),C(1,C(1,B(OWN)),NO),C(2,C(1,B(OWN)),C(1,C(0,C(1,B(OWN))))),C(2,C(1,B(OWN)),C(1,C(1))),C(2,C(1,B(OWN)),C(1,C(2))),C(2,C(1,B(OWN)),C(2,B(h28("pool")),C(0,C(1,B(OWN))))),C(3,C(1,B(OWN)),C(0,B(h28("pool"))),I(1)),C(9,C(1,B(OWN)),C(0,B(OWN)))]
gid=C(0,B(me.v[1][0].v),I(0)); gid2=C(0,B(h32("act")),I(1))
PROPS=[C(1,some(gid2),C(0,I(11),I(0))),C(6),C(3,some(gid2)),C(4,NO,L([]),M([]),C(0,I(1),I(2))),C(5,NO,C(0,NO)),C(0,some(gid2),M([(I(0),I(44))]),some(B(OWN))),C(2,M([(C(1,B(OWN)),I(7))]),some(B(OWN)))]
MORE=[(C(3,I(i),c),dict(certs=L([C(7,B(h28("p")),B(h32("v")))]*i+[c]))) for i in (0,1) for c in ALLC]
MORE+=[(C(4,C(t,C(1,B(OWN)))),dict(votes=M([(C(t,C(1,B(OWN))),M([(gg,C(v)) for gg in (gid,gid2)]))]))) for t in (0,1) for v in (0,1,2)]
for i in (0,1):
    for g_ in PROPS[-2:]: p=C(0,I(100000000000),C(1,B(OWN)),g_); MORE.append((C(5,I(i),p),dict(props=L([p]*(i+1)))))
like=[own()[1],G,out(scr(OWN),val(Q),C(2,d))]
for inf,kw in MORE+OTHER:
    for red in (I(0),d,some(d),inf,C(1,me,some(d)),L([G]),me):
        for o in like:
            for x in ([G],[G,G],[]): go(ctx(inf,red,[(ref(3),o)],x,**kw),"new: other purposes, a lock's look",x is not [])
            go(ctx(inf,red,[(C(0,B(OWN+b"\0"*4),I(0)),o)],[G],**kw),"new: other purposes, input id like our hash")
# every field of the transaction before and after the outputs
vote=lambda ds:M([(C(1,C(0,B(h28("v")))),M([(gid2,C(1))])),(C(2,B(h28("pool"))),M([(gid,C(0)),(gid2,C(2))]))])
p0=C(0,I(100000000000),C(0,B(h28("w"))),C(6)); T1=lambda n:C(0,C(0,C(1,I(n)),C(1)),C(0,C(1,I(n+1000)),C(0)))
FV=dict(refins=(1,[L([]),L([C(0,ref(77),own()[1])]),L([C(0,ref(77),G),C(0,ref(100,1),own()[1])]),L([C(0,ref(k),G) for k in range(1,9)])]),fee=(3,[I(0),I(170000),I(1<<62)]),
 mint=(4,[M([]),M([(B(P1),M([(B(b"token"),I(1))]))]),M([(B(P0),M([(B(b""),I(-5))])),(B(P1),M([(B(b"token"),I(-1)),(B(b"u"),I(1<<62))]))])]),
 certs=(5,[L([]),L([C(0,C(0,B(h28("w"))),NO)]),L([C(7,B(h28("p")),B(h32("v"))),C(8,B(h28("p")),I(600)),C(4,C(0,B(h28("w"))),I(500))])]),
 wd=(6,[M([]),M([(C(0,B(h28("w"))),I(0))]),M([(C(0,B(h28("w"))),I(5)),(C(0,B(h28("x"))),I(7))])]),
 vr=(7,[C(0,C(0,C(0),C(1)),C(0,C(2),C(1))),T1(1800000000000),C(0,C(0,C(0),C(1)),C(0,C(1,I(5)),C(0))),C(0,C(0,C(1,I(5)),C(1)),C(0,C(2),C(1)))]),
 sig=(8,[L([]),L([B(OWN)]),L([B(bytes([k])*28) for k in range(9)])]),
 dats=(10,[M([]),M([(B(hashlib.blake2b(cbor(I(5)),digest_size=32).digest()),I(5))]),M([(B(hashlib.blake2b(cbor(x),digest_size=32).digest()),x) for x in (I(4),I(5),G)])]),
 tid=(11,[B(h32("tx")),B(bytes(32))]),votes=(12,[M([]),vote(0),M([(C(1,C(0,B(h28("v")))),M([(gid,C(1))]))])]),props=(13,[L([]),L([p0]),L([p0,C(0,I(1),C(0,B(h28("x"))),PROPS[0])])]),
 tre=(14,[NO,some(I(0)),some(I(1<<50))]),don=(15,[NO,some(I(1)),some(I(5*10**9))]))
idx={k:v[0] for k,v in FV.items()}
def setf(c,ch):
    f=list(c.v[1][0].v[1])
    for k,v in ch.items(): f[idx[k]]=v
    return C(0,C(0,*f),*c.v[1][1:])
ROWS=[[G],[far,G],[G,far],[G,G],[bv],[bd],[nd],[],[G,bd],[bd,G]]
for x in ROWS:
    c=sp(x)
    for k,(_,vs) in FV.items():
        for v in vs:
            for l in ([mine],[mine,XR[0]],[XR[2],mine]): go(reds(setf(c,{k:v}),l),"new: one field")
    for (k1,(_,v1)),(k2,(_,v2)) in itertools.combinations(FV.items(),2):
        for a_,b_ in itertools.product(v1[1:],v2[1:]): go(setf(c,{k1:a_,k2:b_}),"new: two fields",len(x)==1)
r=random.Random(f"fields {seed}")
for i in range(NR//2): c=sp(r.choice(ROWS)); c=setf(c,{k:r.choice(v[1]) for k,v in FV.items()}); go(reds(c,r.choice(([mine],[mine],[mine,r.choice(XR)]))),"new: all fields",i<1500)
# the new coin's datum: records with the number at any place, nested, more than one number
for n0 in (4,0,-1,-2,(1<<64)-1):
    n=I(n0+1); O=I(n0); z=B(b"")
    for dd in [C(t,*f) for t in (0,1,2,6,7,127,128,1000) for f in ([n],[z,n],[O,n],[n,O],[n,n],[C(2,n)])]+[L([n]),L([O,n]),L([n,O]),L([L([n])]),M([(n,z)]),M([(z,n)]),M([(n,n)]),M([(O,n)]),B((n0+1&255).to_bytes(1,"big")),B(b"\0"*32),B(cbor(n)),n,O]:
        for rs in (NO,RS[0]): g=out(A,V,C(2,dd),rs); go(sp([g],d=O),"new: shaped datums"); go(sp([far,g],d=O),"new: shaped datums"); go(sp([out(A,V,C(2,n)),g],d=O),"new: shaped datums"); go(sp([g,out(A,V,C(2,n))],d=O),"new: shaped datums"); go(sp([g],d=dd),"new: shaped datums, both")
# our address under every form; every value shape
VS=[val(Q),val(1),val((1<<63)-1),val(Q,[(P0,b"",1)]),val(Q,[(P1,x,k+1) for k,x in enumerate(NM)]),val(Q,[(p,x,(1<<63)-1) for p in (P0,P1,P2,P3) for x in NM])]
for a_ in [scr(OWN),A,scr(OWN,SK("w")),scr(OWN,PT(5,1,0)),scr(OWN,PT(0,0,0))]:
    for v,w_ in itertools.product(VS,VS):
        go(sp([out(a_,w_,N1)],a=a_,v=v),"new: value x value x address"); go(sp([out(a_,v,N1),out(a_,w_,N1)],a=a_,v=v),"new: value x value x address"); go(sp([out(a_,w_,N1),out(a_,v,N1)],a=a_,v=v),"new: value x value x address")
print("sha256",SHA,"part",PART,"of",PARTS,"seed",seed); print("group: contexts, allowed, differences"); [print(f"  {g:60}",*t) for g,t in tot.items()]
pos=[t for g,t in tot.items() if "impossible" not in g]; print("total possible",*[sum(t[i] for t in pos) for i in range(3)],"| impossible",*[sum(t[i] for g,t in tot.items() if "impossible" in g) for i in range(3)])
for m in MM: print(f"  mutant {m[0]:50}","caught, first by: "+m[5] if m[2] else "MISSED",f"| right ones it allows: {m[4]}, looked at {m[3]}")
print("mutants",len(MM),"caught",sum(m[2]>0 for m in MM)); print("most of the reference's mem and cpu:",*RAT); [print("DEARER",g,*x) for g,x in DEAR.items()]
