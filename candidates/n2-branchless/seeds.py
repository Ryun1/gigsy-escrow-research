import sys; sys.path[:0]=['lab','candidates/n2-branchless']
from sweep2 import *
import itertools
H='candidates/n2-branchless/seed-'
for rd,m,opn,inl,dat in itertools.product(RDs,Ms,(0,1),(0,1),("let","in")):
    b=None
    for fp,rp,dp,rev in itertools.product((0,2,5),(3,4,5),(2,4) if dat=="let" else (2,),(0,1)):
        s=build(m,rd,fp,rp,dp,rev,opn,inl,dat); t=uplc.parse(s); n=uplc.bits(t)
        if b is None or n<b[0]: b=(n,s,t)
    r=cost.score(b[2]); print(rd,m,opn,inl,dat,b[0],r["award"])
    if 5.5*b[0]+r["award"]-44*r["bytes"]<13042+75: open(H+f"{rd}{m}{opn}{inl}{dat}.src","w").write(b[1])
