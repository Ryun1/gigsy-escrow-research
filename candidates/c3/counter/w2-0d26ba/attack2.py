import sys; sys.path.insert(0,'../w-0d26ba')
from attack import *
import attack
# more than one redeemer, whatever else is right or wrong: all must be refused
A={}
for r in (2,3,4,20):
    for nm,o in dict(good=[good,W],script=[out(d=inl(I(1)),s=some(H))],hash=[out(d=C(1,H))],wrong=[out(d=inl(I(5)))],lst=[out(d=inl(L(I(1))))],twice=[good,good]).items():
        for n in (0,41,-1): A[f'{r} redeemers {nm} {n}']=ctx(n=n,reds=r,outs=[out(d=inl(I(n+1)))]+o[1:] if nm=='good' else o)
B1=ctx(outs=[good],reds=1); ref_=engine.Program(str(R/'lab/c3/work/counter.ref.hex'))
for f in sys.argv[1:]:
    p=engine.Program(f); assert run(p,B1)[0]; d=[n for n,c in A.items() if run(p,c)[0]!=run(ref_,c)[0]]; print(f,len(A),'more, differences:',d, 'theirs allows',sum(run(ref_,c)[0] for c in A.values()))
