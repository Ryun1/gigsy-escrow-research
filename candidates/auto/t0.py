import time; from core import *
r=named(cost.load(ROOT/"candidates/record-224.src")); f=comp(r)
t=time.time(); print(bitsof(r), runtime(f), award(bitsof(r),runtime(f)), time.time()-t)
assert uplc.encode(uplc.parse(show(r)))==open(next((ROOT/"data/intel").glob("*224.hex"))).read().strip()
t=time.time(); S=suite(3000,1); print('suite',time.time()-t, sum(w for _,w in S),'allowed')
t=time.time(); print('diffs',sum(allowed(f,a)!=w for a,w in S), time.time()-t)
