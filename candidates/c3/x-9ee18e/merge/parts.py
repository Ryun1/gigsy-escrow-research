#!/usr/bin/env python3
"""parts.py FILE..   a merged escrow's bits split by who runs them (visits on the scored award and refund), its runs, and the slack against the two programs alone.
Smooth price = 5.5 x bits + run. slack of a path = its smooth price without the other path's own code, less the best one-path program's smooth price"""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parents[3]; sys.path[:0]=[str(R/"candidates/c3/x-f4d10f/profile")]
import prof, uplc
ctx=prof.scored("escrow")
def runs(t):
    x,_,_=prof.measure(t,ctx); r=[]
    for c in ctx:
        prof.C_[0]=0
    return x
ALONE=dict(award=("a5.src",1311,2417.01),refund=("r5.src",791,1170.82))
def one(f):
    t=uplc.parse("".join(l for l in open(f) if not l.startswith(";"))); x,_,_=prof.measure(t,ctx); rr=[]
    for c in ctx:
        y,fx,_=prof.measure(t,[c]); rr.append(y.run+fx)
    d=dict(both=0,award=0,refund=0,never=0)
    def go(n):
        a,b=n.vis; k="both" if a and b else "award" if a else "refund" if b else "never"; d[k]+=n.own
        for z in n.kids: go(z)
    x,_,_=prof.measure(t,ctx); go(x); d["both"]+=24
    return d,rr
if __name__=="__main__":
    A=5.5*ALONE["award"][1]+ALONE["award"][2]; B=5.5*ALONE["refund"][1]+ALONE["refund"][2]
    print(f"alone, smooth: award {A:.0f}, refund {B:.0f}")
    for f in sys.argv[1:]:
        d,(ra,rb)=one(f); b=sum(d.values()); sa=5.5*(b-d['refund'])+ra-A; sb=5.5*(b-d['award'])+rb-B
        print(f"{Path(f).name:26} bits {b} = both {d['both']} + award {d['award']} + refund {d['refund']} + never {d['never']} | runs {ra:.0f} {rb:.0f} | smooth {5.5*b+(ra+rb)/2:.0f} = alone {(A+B)/2:.0f} + own code {5.5*(d['award']+d['refund'])/2:.0f} + slack/2 {sa/2:.0f} + {sb/2:.0f}")
