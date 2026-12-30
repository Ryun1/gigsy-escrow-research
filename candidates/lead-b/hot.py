"""hot.py FILE: per-node dynamic cost (own steps and builtins, averaged over awards) and static bits, printed as a tree of the biggest nodes."""
import sys; sys.path.insert(0,'candidates/auto')
from core import *
from collections import defaultdict
import core
t=named(cost.load(sys.argv[1])); acc=defaultdict(float); cnt=defaultdict(int); ids={}
def wrap(t,path=()):
    pass
_o=core.comp
def comp2(t,env=()):
    f=_o(t,env); n=id(t); ids[n]=t
    def g(e):
        a=C_[0]; r=f(e); acc[n]+=C_[0]-a; cnt[n]+=1; return r
    return g
core.comp=comp2
f=comp2(t); print(runtime(f)); N=len(AW)
def bitsz(t,env): 
    return uplc.bits(t,0)
def go(t,d,env):
    a=acc[id(t)]/N; b=uplc.bits(db(t,env),0) if t[0]!='v' else 12
    if a>25 or b>60: print(f"{'  '*d}{a:7.0f}L x{cnt[id(t)]/N:4.1f} {b:5}b  {show(t)[:90]}")
    k=t[0]
    if k=='l': go(t[2],d+1,(*env,t[1]))
    elif k=='a': go(t[1],d+1,env); go(t[2],d+1,env)
    elif k=='c':
        go(t[1],d+1,env)
        for x in t[2]: go(x,d+1,env)
go(t,0,())
