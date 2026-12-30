"""Targeted contexts: candidate vs the real contract's bytecode, per run and per transaction."""
import sys, itertools, random
from pathlib import Path
R=Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path.insert(0,str(R/"lab"))
import uplc, cost
from ctx import *
from fuzz import ok
P=sys.argv[1] if len(sys.argv)>1 else str(R/"candidates/gigsy-217.src")
t,real=cost.load(P),cost.load(R/"data/intel/2026-12-27T1358-Ennyw-1193.hex")
K=lambda c:h28(c); key=lambda h,st=C(1):C(0,C(0,h),st); scr=lambda h,st=C(1):C(0,C(1,h),st)
sk=lambda b:C(0,C(0,C(0,K(b)))); ss=lambda b:C(0,C(0,C(1,K(b)))); sp=C(0,C(1,I(5),I(6),I(7)))
SELF=K(SCRIPT); PO=K(1); BU=K(2)
def o(a,ada=100*ADA,toks=(),d=C(0),rs=C(1)):
    g={}
    for p,n,q in toks: g.setdefault(p,[]).append((B(n),I(q)))
    return C(0,a,M((B(b""),M((B(b""),I(ada)))),*[(B(p),M(*sorted(g[p],key=lambda x:x[0][1]))) for p in sorted(g)]),d,rs)
def tx(ins,outs,sig,reds,lo=None,hi=None,mint=M(),refs=(),wd=M(),extra_reds=()):
    """ins: [(ref,out,datum|None)]; reds: {ref_repr:redeemer} for locks. Returns runs for locks."""
    ins=sorted(ins,key=lambda p:(p[0][1][1][0][1],p[0][1][1][1][1]))
    sig=sorted(set(s[1] for s in sig)); rm=[(C(1,r),reds[repr(r)]) for r,_,d in ins if repr(r) in reds]+list(extra_reds)
    T=C(0,L(*[C(0,r,x) for r,x,_ in ins]),L(*refs),L(*outs),I(200000),mint,L(),wd,rng(lo,hi),L(*[B(s) for s in sig]),M(*rm),M(),B(b"\x09"*32),M(),L(),C(1),C(1))
    return [C(0,T,reds[repr(r)],C(1,r,C(0,d) if d is not None else C(1))) for r,_,d in ins if repr(r) in reds]
n=diffs=yes=0; seen={}
def check(name,runs):
    global n,diffs,yes
    a=[ok(real,c) for c in runs]; b=[ok(t,c) for c in runs]; n+=1; yes+=all(a)
    if all(a)!=all(b):
        diffs+=1; seen.setdefault(name.split("|")[0],[0,name,a,b])[0]+=1
def lock(b,ix=0,ada=100*ADA,st=C(1),d=datum(),toks=(),rs=C(1),inline=True):
    return (ref(b,ix),o(scr(SELF,st),ada,toks,C(2,d) if d and inline else (C(1,B(b"\x77"*32)) if d else C(0)),rs),d)
coin=lambda b,a=key(PO,sk(17)):(ref(b),o(a,77*ADA),None)
AW=lambda a:C(0,a)
D=DEADLINE
# 1 datum shapes x redeemer
bb=lambda *x:B(bytes(x))
dats=[datum(),C(1,PO,I(D)),C(7,PO,I(D)),C(200,PO,I(D)),C(0,PO),C(0,PO,I(D),I(1)),C(0,PO,B(b"")),C(0,PO,C(0)),C(0),C(0,I(1),I(D)),I(1),PO,L(PO,I(D)),L(),M(),M((PO,I(D))),
 C(0,C(0,PO),I(D)),C(0,L(PO),I(D)),C(0,B(b""),I(D)),C(0,B(b"\x01"*32),I(D)),C(0,PO,I(-1)),C(0,PO,I(0)),C(0,PO,I(2**70)),C(0,PO,I(-2**200)),C(0,SELF,I(D)),C(0,BU,I(D)),key(PO),key(BU,sk(18)),C(0,key(PO),I(D)),C(0,C(0,PO,I(D)),I(D)),C(0,ref(5),I(D)),ref(5),None,C(0,C(1,PO)),C(1,PO)]
wins=[key(BU),key(BU,sk(18)),key(BU,ss(9)),key(BU,sp),key(PO),key(PO,sk(17)),key(PO,sk(2)),scr(PO),scr(PO,sk(17)),scr(PO,ss(9)),scr(BU),scr(SELF),scr(SELF,sk(3)),key(SELF)]
oddr=[C(1),C(0),C(2),C(3),C(1,I(0)),C(0,key(BU),I(0)),C(0,key(BU),key(BU)),C(0,PO),C(0,C(1)),C(0,C(0)),I(0),I(1),L(),L(key(BU)),M(),B(b""),C(1,key(BU)),C(2**70,key(BU)),C(0,C(0,C(0,BU))),C(0,C(0,C(0,BU),C(1),C(1))),C(0,C(1,C(0,BU),C(1))),C(0,C(0,C(2,BU),C(1))),C(0,C(0,C(0,BU,BU),C(1))),C(0,ref(5)),C(0,datum()),C(0,C(1,ref(5),C(0,datum())))]
sigs=[[PO],[BU],[],[PO,BU],[SELF],[PO,SELF],[K(3),PO],[BU,K(3)]]
for d,w,s in itertools.product(dats,wins,sigs):
    for lo in (None,D+1):
        l=lock(5,d=d); check(f"award w={w} | d={d} s={s}",tx([l,coin(1)],[o(w),o(key(PO,sk(17)),76*ADA)],s,{repr(l[0]):AW(w)},lo))
for d,r,s,lo in itertools.product(dats,oddr+[C(0,x) for x in dats if x],sigs[:4],[None,D-1,D,D+1,0]):
    l=lock(5,d=d); check(f"oddred r={r}| d={d} s={s} lo={lo}",tx([l,coin(1)],[o(key(BU)),o(key(BU),1*ADA)],s,{repr(l[0]):r},lo))
print("part1",n,yes,diffs)
# 2 poster key in a script-hash slot etc / datum key is own script hash: SELF can only sign if a vkey hashes to it (excluded by collision resistance), kept as a probe
# 3 multi-asset, large values
big=[(bytes([p])*28,bytes([a,b]),q) for p in (0x01,0x5c,0xff) for a in range(4) for b in range(3) for q in (2**63-1,)]
odd=[(b"\x00"*28,b"",1),(b"\x00"*28,b"\x00",1),(b"\x00"*28,b"a"*32,2**63-1),(SELF[1],b"",5)]
for la,pa,lt,pt in itertools.product([1,ADA,2**31,2**53,45*10**15],[-1,0,1],[(),big,odd],[(),big,odd]):
    for order in range(2):
        l=lock(5,ada=la,toks=lt); outs=[o(key(BU),max(la-1,1),big),o(key(BU),max(la+pa,1),pt)]
        check(f"value la={la} pa={pa}",tx([l,coin(1)],outs[::1-2*order],[PO],{repr(l[0]):AW(key(BU))}))
# 4 two and three locks
R=random.Random(7); rr=[AW(key(BU)),AW(key(K(3))),AW(scr(SELF)),AW(scr(PO)),C(1),C(2),C(0,key(BU),I(0)),I(0)]
for i in range(6000):
    k=R.choice([2,2,2,3]); bs=R.sample(range(1,12),k) if R.random()<.7 else [5]*k
    ls=[lock(b,ix=j,ada=R.choice([100*ADA,2*ADA,7000*ADA]),st=R.choice([C(1),C(1),sk(3),ss(9),sp]),d=R.choice([datum(),datum(),datum(),datum("builder"),C(3,PO,I(D-5)),C(0,PO),None,C(0,SELF,I(D))]),toks=R.choice([(),big]),inline=R.random()<.8) for j,b in enumerate(bs)]
    ins=ls+[(ref(b),o(a,77*ADA),None) for b,a in [(R.randint(20,60),key(PO,sk(17))),(0,key(SELF)),(13,scr(K(0x5d)))] if R.random()<.5]
    outs=[o(R.choice([key(BU),key(K(3)),scr(SELF),scr(PO)]),R.choice([100*ADA,7200*ADA,ADA])) for _ in range(R.randint(1,4))]
    check(f"multi {k}| {i}",tx(ins,outs,R.choice([[PO],[PO,BU],[PO,BU,K(3)]]),{repr(l[0]):R.choice(rr) for l in ls},R.choice([None,D+1,D])))
# 5 single lock next to look-alike inputs (key credential with the script's hash; another script), reference scripts, datum hash, refs to another lock
for f in range(2):
  for a in (key(SELF),key(SELF,ss(9)),scr(K(0x5d)),scr(PO)):
    for r in (AW(key(BU)),C(1)):
      for s in ([PO],[BU]):
        l=lock(5,rs=C(0,K(0x5c)),inline=bool(f)); check(f"lookalike {a}",tx([l,(ref(1 if f else 9),o(a,77*ADA),None)],[o(key(BU),rs=C(0,SELF),d=C(2,datum()))],s,{repr(l[0]):r},D+1,refs=[C(0,ref(3),lock(3)[1])]))
# 6 mint, withdraw, cert + spend in one transaction: the other purpose must fail too
def other(l,r,purp,lo=None):
    c=tx([l],[o(key(BU))],[PO],{repr(l[0]):r},lo,mint=M((SELF,M((B(b"aa"),I(1))))),extra_reds=[(purp,r)])
    T=c[0][1][1][0]; return c+[C(0,T,r,purp)]
for r in (AW(key(BU)),C(1),AW(ref(5)),AW(scr(PO))):
    cred=C(1,SELF)
    for purp in (C(0,SELF),C(2,cred),C(3,I(0),C(0,cred,C(1))),C(3,I(0),C(2,cred,C(0,PO))),C(3,I(0),C(3,cred,C(0,PO),I(2*ADA))),C(3,I(0),C(9,cred,C(0,PO))),C(4,C(1,cred)),C(4,C(0,cred)),C(5,I(0),C(0,I(1),cred,C(0,C(1),M(),C(0,SELF))))):
        c=other(lock(5),r,purp,D+1); check(f"purpose {purp[1][0]} alone",[c[1]]); check(f"purpose {purp[1][0]} with spend",c)
print(f"{P}: {n} transactions, {yes} allowed by the real contract, {diffs} differences")
for k,v in seen.items(): print(v[0],v[1][:420],"real",v[2],"cand",v[3])
