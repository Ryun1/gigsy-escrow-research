import sys
from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parent/"n1-exotic")); sys.path.insert(0,str(H))
from run import *          # extended builtins, real()
import check
from ctx import *
H=Path(__file__).resolve().parent   # run/ext export their own H
def W(who): return addr(who)
def tx(red, locks=(("contract",None),), outs=None, lo=None, signers=("poster",), d=None, amt=100*ADA):
    d=d or datum(); ins=[(ref(5+i),out(w,amt,d,x)) for i,(w,x) in enumerate(locks)]
    reds=red if isinstance(red,list) else [red]*len(ins)
    return [core.mk(context(ins,outs,list(signers),r,q,d,lo)) for (q,_),r in zip(ins,reds)]
T=[(b"\xab"*28,b"tok",7)]
pay=[out("builder",100*ADA)]; A=AWARD("builder"); hs=lambda st:C(0,C(1,h28(1)),st)
def pays(a,ada=100*ADA): return [C(0,a,value(ada),C(0),C(1))]
PROBES={
 "tokens":[tx(A,(("contract",T),),pay)],
 "staking":[tx(A,(("contract",None),("staked",None)),pay), tx(REFUND,(("contract",None),("staked",None)),pay,lo=DEADLINE+1)],
 "two-locks":[tx(A,(("contract",None),("contract",None)),pay), tx(REFUND,(("contract",None),("contract",None)),pay,lo=DEADLINE+1),tx([A,REFUND],(("contract",None),("contract",None)),pay,lo=DEADLINE+1)],
 "empty":[tx(C(0),outs=pay),tx(C(0),outs=pay,lo=DEADLINE-5),tx(C(0),outs=pay,lo=DEADLINE+5)],
 "extra":[tx(C(0,W("builder"),I(1)),outs=pay),tx(C(0,W("builder"),W("builder")),outs=pay),tx(C(1,W("builder")),outs=pay,lo=DEADLINE+5)],
 "tag2":[tx(C(2),outs=pay,lo=DEADLINE+5),tx(C(2,W("builder")),outs=pay,lo=DEADLINE+5)],
 "script-win":[tx(C(0,hs(C(1))),outs=pays(hs(C(1))))],
 "self":[tx(AWARD("poster"),outs=[out("poster",100*ADA)])],
 "underpaid":[tx(A,outs=pays(W("builder"),1))],
}
def holes(f): return [n for n,l in PROBES.items() if any(core.allowed(f,r)!=core.allowed(core.REAL,r) for r in l)]
def price(s):
    t=uplc.parse(s); r=real(t)
    if r[0] is None: return None,r[1]
    f=core.comp(core.named(t)); return r, holes(f), len(check.quick(t))
