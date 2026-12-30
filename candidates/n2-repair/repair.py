"""repair.py SEED.src LIMIT_AWARD SECONDS: every one-place edit of an unsafe seed whose price stays under LIMIT; keep those that fix the holes."""
from lib import *; import time, math
seed=sys.argv[1]; LIM=int(sys.argv[2]); T0=time.time(); TMAX=float(sys.argv[3])
t0=core.named(uplc.parse(Path(seed).read_text()))
FL=[(r,core.allowed(core.REAL,r)) for l in PROBES.values() for r in l]
f0=core.comp(t0); bad=[x for x in FL if core.allowed(f0,x[0])!=x[1]]; good=[x for x in FL if x not in bad]
AW=[([c],True) for c in core.AW]+[([core.mk(c)],True) for c in ctx.REFUNDS]
tests=bad+AW[:1]+AW[-1:]+good+AW[1:-1]
print(seed,"seed fails",len(bad),"probes",flush=True)
CON=[("k","unit",()),("k","bool",True),("k","bool",False),("e",)]
BU=[("b",n) for n in "headList tailList dropList unConstrData unIData unBData unListData listData unMapData equalsData mkCons constrData".split()]
def edits(x,env,put):
    V_=[("v",n) for n in env]; at=V_+CON+BU
    for a in at: yield put(a); yield put(("c",a,(x,))); yield put(("a",a,x)); yield put(("a",x,a)); yield put(("c",x,(a,)))
    for a in V_:
        for b in at:
            yield put(("c",a,(x,b))); yield put(("c",a,(b,x))); yield put(("a",a,b)); yield put(("c",a,(b,)))
    for a in BU:
        for b in V_: yield put(("a",a,b)); yield put(("a",("a",a,b),x)); yield put(("a",("a",a,x),b))
    for a in V_:
        yield put(("c",x,(a,("e",)))); yield put(("c",x,(("e",),a)))
        for b in V_: yield put(("c",x,(a,b)))
    k=x[0]
    if k=="l": yield from edits(x[2],(*env,x[1]),lambda y:put(("l",x[1],y)))
    elif k=="a":
        yield from edits(x[1],env,lambda y:put(("a",y,x[2]))); yield from edits(x[2],env,lambda y:put(("a",x[1],y)))
    elif k=="c":
        yield from edits(x[1],env,lambda y:put(("c",y,x[2])))
        for i,b in enumerate(x[2]): yield from edits(b,env,lambda y,i=i:put(("c",x[1],(*x[2][:i],y,*x[2][i+1:]))))
import random
mb=int((LIM-core.runtime(f0)+30)//44-2)*8-1  # bit cap: run time may fall by at most 30
print('bit cap',mb,'seed bits',core.bitsof(t0))
n=k1=0; best={}; seen=set()
def loc(t,env,put):
    # with a 4th argument 'find': only edits inside find's body, the place of the one-lock check
    if t[0]=='a' and t[1][0]=='l' and t[1][1].startswith('find'): return t[2],env,lambda y:put(('a',t[1],y))
    if t[0]=='l': return loc(t[2],(*env,t[1]),lambda y:put(('l',t[1],y)))
    return loc(t[1],env,lambda y:put(('a',y,t[2])))
L=list(edits(*(loc(t0,(),lambda y:y) if "find" in sys.argv else (t0,(),lambda y:y)))); random.Random(1).shuffle(L); print(len(L),"edits",flush=True)
if 'NEAR' in sys.argv:
    sd=core.bitsof(t0); L=[(core.bitsof(t),t) for t in L]; L=[t for b,t in L if sd-22<=b<sd]; print('near edits',len(L),flush=True); T0=time.time()
if "CONTROL" in sys.argv: # is the known repair among the edits, and does it pass the filter?
    kn=uplc.parse(Path(seed).read_text().replace(") range)]",") (case tag error range))]")); kk=core.key(core.named(kn)); L=[t for t in L if core.key(t)==kk] if 'GEN' in sys.argv else [core.named(kn)]; print("control: filter run on",len(L),"known repair"); mb=9999; T0=time.time()
for t in L:
    if time.time()-T0>TMAX: print("time limit at",n); break
    n+=1; b=core.bitsof(t)
    if b>mb: continue
    f=core.comp(t); k1+=1; m=0
    try:
        for r,w in tests:
            if core.allowed(f,r)!=w: break
            m+=1
    except (RecursionError,TypeError): continue
    if m<len(tests): continue
    rt=core.runtime(f); aw=core.award(b,rt)
    if aw>LIM: continue
    d=len(check.quick(uplc.parse(core.show(t))))
    if d<=60:
        key=(round(aw),b,d)
        if key not in best: best[key]=core.show(t); print("HIT",key,flush=True); (H/f"UNSAFE-hit-{Path(seed).stem[-14:]}-{round(aw)}-{b}-{d}.src").write_text(core.show(t)+"\n")
print("tried",k1,"of",n,"hits",len(best),f"{time.time()-T0:.0f}s")
