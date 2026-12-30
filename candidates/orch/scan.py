"""scan.py [LIMIT]: every candidate file in the repo priced under LIMIT, with quick exactness and theft tests. Finalists still need finalcheck.sh."""
import sys, hashlib; from pathlib import Path
sys.path.insert(0,'lab'); import uplc, cost, fuzz, marker, random
from ctx import *
LIM=int(sys.argv[1]) if len(sys.argv)>1 else 13135
real=cost.load('data/intel/2026-12-27T1358-Ennyw-1193.hex'); own,A,d=ref(5),100*ADA,datum()
def cs():
    lock=out("contract",A,d); st=out("staked",A,d); two=[(own,lock),(ref(9),out("thief",A))]; rev=[(ref(2),out("thief",A)),(own,lock)]
    W=[C(0,C(1,h28(1)),C(1)),addr("builder"),addr("poster"),addr("poster*"),addr("other"),d,own,lock,value(5*ADA),C(0),C(1),h28(1),I(0),C(0,C(0)),C(0,h28(1)),C(1,own,C(0,d)),rng(None),rng(DEADLINE+1),bound(None,0),C(0,B(b'')),L(h28(1))]
    for ins in (two,rev):
        for w in W:
            for r in (C(0,w),C(0,w,I(0)),C(1,w),C(2,w)):
                for paid in (A,A-1):
                    outs=[C(0,w,value(paid),C(0),C(1))] if W.index(w)<5 else [out("thief",paid)]   # only real addresses can be an output's address
                    for lo in (None,DEADLINE+1): yield [context(ins,outs,["poster"],r,own,d,lo)]
        for sg in ([],["builder"],["builder","poster"],["poster","thief"]):
            for r in (AWARD("builder"),REFUND,C(0),C(3)):
                for lo in (None,DEADLINE,DEADLINE+1): yield [context(ins,[out("builder",A)],sg,r,own,d,lo)]
    for i,j in ((1,5),(5,7)):
        for a in (lock,st):
            for b in (lock,st):
                I_=[(ref(i),a),(ref(j),b)]
                for r1 in (AWARD("builder"),REFUND):
                    for r2 in (AWARD("builder"),REFUND): yield [context(I_,[out("builder",A)],["poster"],r1,ref(i),d,DEADLINE+1),context(I_,[out("builder",A)],["poster"],r2,ref(j),d,DEADLINE+1)]
CASES=list(cs()); R=random.Random(99); CASES+=[fuzz.gen(R) for _ in range(300)]
WANT=[all(fuzz.ok(real,c) for c in r) for r in CASES]
seen={}; n=0
for p in Path('candidates').rglob('*'):
    if p.suffix not in('.src','.hex') : continue
    try: t=cost.load(p); s=cost.score(t)
    except Exception: continue
    n+=1; k=repr(t)
    if s['award']>=LIM or k in seen: continue
    seen[k]=1; bad=0
    for r,w in zip(CASES,WANT):
        try: g=all(fuzz.ok(t,c) for c in r)
        except Exception: g=None
        if g!=w: bad+=1
        if bad>5: break
    if bad==0 or (s['award']<12856 and bad<=5): print(s['award'],s['bytes'],s['bits'],p,'EXACT so far' if not bad else f'{bad} differences')
print(n,'files priced,',len(seen),'distinct under',LIM,';',len(CASES),'quick cases,',sum(WANT),'allowed')
