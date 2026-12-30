"""A hit returns \\_ x x: the award's leftover fields pass straight through, the signer search is handed unit."""
import sys,itertools; sys.path[:0]=['candidates/ram-find','candidates/auto','lab']
import hs; from core import *
def base(sig):
    b=hs.BASE.replace(hs.E_,"[#equalsData creator (case [#unConstrData [fst w]] (\\ t (case t #headList #listData)))]")
    b=hs.sub(b,"(\\ w rest ","(\\ w ")
    i=b.index("(case (case [#tailList txr]"); j=b.index(") rest)",i); b=b[:i]+b[i+6:j+1]+b[j+7:]
    S="(case sg [search [#equalsData creator]])"
    if sig=="last": b=hs.sub(b,S,f"[{S} unit]")
    if sig=="ins": b=hs.sub(b,f"(\\ _ {S})","(\\ _ unit)"); b=hs.sub(b,"]))]) ins]","]))]) ["+S+" ins]]") if b.count("]))]) ins]")==1 else b.replace(" ins]]"," ["+S+" ins]]")
    if sig=="own": b=hs.sub(b,f"(\\ _ {S})","(\\ _ unit)"); b=hs.sub(b,"[#equalsData ref own]",f"[#equalsData ref [{S} own]]")
    return b
D=dict(hs.D0); D['search']="(\\ g [walk (\\ s h t (case [g h] (case t [s s]) (\\ _ x x)))])"; dep=dict(lov=(),u=(),walk=(),search=("walk",),fst=("u",))
D2=dict(D); D2['search']="(\\ g raw _ [walk (\\ s h t (case [g h] (case t [s s]) (\\ x x))) raw])"
def orders(b0,D):
    N=list(D)
    for p in itertools.permutations(N):
        if any(p.index(d)>p.index(n) for n in N for d in dep[n]): continue
        for cuts in itertools.product((0,1),repeat=len(N)-1):
            gs=[[p[0]]]; bad=False
            for n,c in zip(p[1:],cuts):
                if c and not any(d in gs[-1] for d in dep[n]): gs[-1].append(n)
                elif c: bad=True; break
                else: gs.append([n])
            if bad: continue
            b=b0
            for g in reversed(gs): b="["+f"(\\ {' '.join(g)} {b}) "+" ".join(D[n] for n in g)+"]"
            yield b
if __name__=="__main__":
    S=suite(300,5); best=None
    for sig in ("last","ins"):
        for nm,d in (("walk",D),("raw",D2)):
            try: b0=base(sig); P=list(orders(b0,d)); t=named(uplc.parse(P[0])); rt=runtime(comp(t))
            except Exception as e: print(sig,nm,repr(e)[:120]); continue
            if rt is None: print(sig,nm,"rt fail"); continue
            r=min((bitsof(named(uplc.parse(p))),i) for i,p in enumerate(P)); p=P[r[1]]; f=comp(named(uplc.parse(p)))
            print(sig,nm,r[0],round(rt,1),'award',round(award(r[0],rt),1),'diffs',sum(allowed(f,c)!=w for c,w in S),flush=True)
            if best is None or award(r[0],rt)<best[0]: best=(award(r[0],rt),p); open('candidates/ram-find/idr-best.src','w').write(p+"\n")
