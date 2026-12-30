"""Targeted: mostly-valid transactions with one lock or two, stressing extra redeemer fields, repeated winner outputs, misses."""
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../lab')
import uplc, cost, fuzz
from ctx import *
def gen(R):
    ids=R.sample(range(1,60),8); nl=R.choice([1,1,1,1,2]); d=datum(); own=[]; ins=[]
    amt=100*ADA
    for _ in range(nl):
        r=ref(ids.pop(),R.randint(0,1)); own.append((r,d)); ins.append((r,out(R.choice(["contract","staked"]),amt,d)))
    for _ in range(R.randint(0,4)): ins.append((ref(ids.pop(),R.randint(0,1)),out(R.choice(["poster","builder","other","poster*","thief"]),R.choice([amt,5*ADA]),R.choice([None,d]))))
    ins.sort(key=lambda p:(p[0][1][1][0][1],p[0][1][1][1][1]))
    win=R.choice(["builder","builder*","contract","staked","other","thief","poster","poster*"])
    outs=[out(R.choice([win,win,win,"thief","poster"]),R.choice([amt,amt,amt-1,amt+1,5*ADA])) for _ in range(R.randint(1,5))]
    s=["poster"]+R.sample(["builder","thief"],R.randint(0,2)); R.shuffle(s)
    if R.random()<.1: s.remove("poster")
    extra=R.choice([[],[],[],[],[],[I(0)],[L()],[addr(win)],[L(I(1)),I(2)],[M()],[C(0,addr(win),addr(win))],[out("contract",amt)]])
    red=C(0,addr(win),*extra) if R.random()<.7 else C(R.choice([1,1,1,1,1,2]),*extra)
    lo=R.choice([None,DEADLINE,DEADLINE+1,DEADLINE+HOUR,DEADLINE+HOUR]) 
    return [context(ins,outs,s,red,r,dd,lo,None) for r,dd in own]
p,n,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); R=random.Random(seed)
t,real=cost.load(p),cost.load(uplc.ROOT/"data/intel/2026-12-27T1358-Ennyw-1193.hex"); y=bad=0
for i in range(n):
    rs=gen(R); w=all(fuzz.ok(real,c) for c in rs); g=all(fuzz.ok(t,c) for c in rs); y+=w; bad+=w!=g
    if w!=g and bad<3: print("DIFF",i,w,g,rs[0][1][1][1])
print(f"targeted {n} seed {seed}: {y} allowed, {bad} differences")
