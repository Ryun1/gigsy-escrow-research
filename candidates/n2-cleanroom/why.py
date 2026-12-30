import sys,random; sys.path.insert(0,'lab')
import fuzz,cost,uplc
real=cost.load(uplc.ROOT/"data/intel/2026-12-27T1358-Ennyw-1193.hex")
t={n:cost.load('candidates/n2-cleanroom/%s.sq.src'%n) for n in sys.argv[1:]}
for seed,want in ((3,(365,4399)),(4,(1792,1968))):
    R=random.Random(seed)
    for i in range(5000):
        runs=fuzz.gen(R)
        if i in want: print(seed,i,'inputs',len(runs[0][1][1][0][1][1][0][1]),'purpose',runs[0][1][1][2][1][0],{n:all(fuzz.ok(x,c) for c in runs) for n,x in t.items()})
