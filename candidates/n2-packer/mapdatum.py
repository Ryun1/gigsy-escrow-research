"""mapdatum.py FILE..: locks whose datum holds a Map, an Int or nothing where the deadline should be, spent with every small redeemer.
Finds contracts that rely on 'the deadline is not a Map' to tell an award from a refund."""
import sys; from pathlib import Path; R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"candidates/auto"),str(R/"lab")]
import core, cost
from ctx import *
def cases():
    P=h28(1); M0=value(5*ADA); own=ref(5)
    second=[[],[I(DEADLINE)],[I(0)],[I(500*ADA)],[M()],[M0],[value(500*ADA)],[M0,I(3)],[B(b"")],[L()],[C(0)],[C(1,I(7))]]
    datums=[C(t,P,*s) for t in (0,1,5) for s in second]
    reds=[C(t,*f) for t in (0,1,2) for f in ([],[addr("builder")],[addr("poster")],[addr("builder"),I(0)],[I(1)],[P],[own])]
    for d in datums:
        for r in reds:
            for pays in ([("builder",100)],[("poster",100)],[("builder",3)]):
                for lo in (None,1,DEADLINE,DEADLINE+1000):
                    for sg in (["poster"],["thief"]):
                        yield [core.mk(context([(own,out("contract",100*ADA,d))],[out(w,a*ADA) for w,a in pays],sg,r,own,d,lo,None))],(d,r,pays,lo,sg)
if __name__=="__main__":
    C_=[(r,i,core.allowed(core.REAL,r)) for r,i in cases()]; print(len(C_),"cases, real allows",sum(w for *_,w in C_))
    for p in sys.argv[1:]:
        f=core.comp(core.named(cost.load(p))); bad=[(w,i) for r,i,w in C_ if core.allowed(f,r)!=w]
        print(p,len(bad),"differences"); [print("   real",w,"datum",i[0],"redeemer",i[1],i[2:]) for w,i in bad[:2]]
