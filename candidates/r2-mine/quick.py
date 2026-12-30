"""quick.py F..: a few hundred pointed cases (seconds): odd redeemers x timing x payouts, one lock. Not a replacement for lab/redeem.py."""
import sys, itertools; sys.path.insert(0,'lab')
import uplc,cost,fuzz
from ctx import *
real=cost.load(uplc.ROOT/"data/intel/2026-12-27T1358-Ennyw-1193.hex")
A=100*ADA; own=ref(5); cases=[]
for d in (datum(),C(0,h28(1))):
    ins=[(ref(2),out("thief",A)),(own,out("contract",A,d))]
    w=addr("builder")
    for tag,f,lo,outs,sg in itertools.product((0,1,2),[(),(w,),(addr("poster"),),(w,I(0)),(d,),(h28(1),)],(None,DEADLINE,DEADLINE+1),([],[out("builder",A)],[out("builder",5)],[out("poster",A)],[out("builder",5),out("builder",A)]),(["poster"],["builder"],["builder","poster"])):
        cases.append(((tag,len(f),lo and lo-DEADLINE,len(outs),sg),context(ins,outs,sg,C(tag,*f),own,d,lo)))
want=[fuzz.ok(real,c) for _,c in cases]
for p in sys.argv[1:]:
    t=cost.load(p); bad=[(n,w) for (n,c),w in zip(cases,want) if fuzz.ok(t,c)!=w]
    print(p,len(cases),"cases",len(bad),"differences",bad[:3])
