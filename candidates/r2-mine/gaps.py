"""gaps.py: transactions the official judge has no case for, run on every posted entry and on our files. WANT = the real contract."""
import sys,glob; sys.path.insert(0,'lab')
import uplc,cost,fuzz
from ctx import *
A=100*ADA; own=ref(5); d=datum(); AFTER=DEADLINE+1000; w=addr("builder")
def o2(who,ada,dat): return C(0,addr(who),value(ada),dat,C(1))
HASH=C(1,B(b"\x77"*32)); INL=lambda x:C(2,x)
lock=o2("contract",A,INL(d)); lockh=o2("contract",A,HASH)
def tx(ins,outs,red,runs,sg=("poster",),lo=None): return [context(sorted(ins,key=lambda p:p[0][1][1][0][1]),outs,list(sg),r,o,x,lo) for o,x,r in runs]
aw=AWARD("builder"); T={}
T["lock by datum hash, other input has an inline datum and 2 ADA, winner paid 2"]=tx([(own,lockh),(ref(9),o2("thief",2*ADA,INL(I(1))))],[out("builder",2*ADA)],aw,[(own,d,aw)])
T["same, winner paid in full"]=tx([(own,lockh),(ref(9),o2("thief",2*ADA,INL(I(1))))],[out("builder",A)],aw,[(own,d,aw)])
T["two datum-hash locks, one payout"]=tx([(own,lockh),(ref(9),lockh)],[out("builder",A)],aw,[(own,d,aw),(ref(9),d,aw)])
T["two datum-hash locks + coin with inline datum, one payout of 2 ADA"]=tx([(own,lockh),(ref(9),lockh),(ref(2),o2("poster",2*ADA,INL(I(1))))],[out("builder",2*ADA)],aw,[(own,d,aw),(ref(9),d,aw)])
T["honest award next to another script's input with a datum"]=tx([(own,lock),(ref(9),o2("other",A,INL(d)))],[out("builder",A)],aw,[(own,d,aw)])
T["honest refund next to another script's input"]=tx([(own,lock),(ref(2),o2("other",A,INL(d)))],[],REFUND,[(own,d,REFUND)],lo=AFTER)
T["three locks, one payout"]=tx([(own,lock),(ref(2),lock),(ref(9),lock)],[out("builder",A)],aw,[(own,d,aw),(ref(2),d,aw),(ref(9),d,aw)])
T["two locks far apart (coins between)"]=tx([(own,lock),(ref(6),out("poster",A)),(ref(7),out("thief",A)),(ref(9),lock)],[out("builder",A)],aw,[(own,d,aw),(ref(9),d,aw)])
x=C(0,w,I(0)); T["award with an extra field"]=tx([(own,lock)],[out("builder",A)],x,[(own,d,x)])
x=C(1,w); T["late refund tag carrying a winner, nobody paid"]=tx([(own,lock)],[],x,[(own,d,x)],lo=AFTER)
x=C(1,w); T["early refund tag carrying a winner, winner paid"]=tx([(own,lock)],[out("builder",A)],x,[(own,d,x)])
for n,m in (("ctx purpose",C(1,own,C(0,d))),("datum",d),("poster key",h28(1)),("lock output",lock),("a value",value(5*ADA))):
    x=C(0,m); T[f"'winner' is the {n}, output underpaid"]=tx([(own,lock)],[out("thief",5*ADA)],x,[(own,d,x)])
real=cost.load(uplc.ROOT/"data/intel/2026-12-27T1358-Ennyw-1193.hex")
fs=[f for f in sorted(glob.glob('../../data/intel/*.hex')) if 'Ennyw-432' not in f]+sys.argv[1:]
ts=[(f.split('/')[-1][-20:],cost.load(f)) for f in fs]
for n,r in T.items():
    want=all(fuzz.ok(real,c) for c in r); bad=[f for f,t in ts if all(fuzz.ok(t,c) for c in r)!=want]
    print(f"{n}: real {'pays' if want else 'refuses'}; disagree: {bad or 'none'}")
print(len(ts),"contracts (432 skipped: builtin missing from the lab)")
