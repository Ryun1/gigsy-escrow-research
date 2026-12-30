"""Exact self-award check by building Constr 0 [creator], with 0 taken from the transaction's own tag. Sweeps the free choices around it."""
import sys, itertools; sys.path.insert(0,'candidates/auto')
from core import *
OPT=dict(zero=("z","0"),miss=("n","false","unit"),adapos=(0,1,2,3,4,5,6),findpos=(0,5),hd=(0,1),ff=(0,1),fall=("purpose","range"),ctx=(0,1),swap=(0,1),dl=(0,1),lov=(0,1),chk=("cons","ld"))
def build(o,order):
    H="hd" if o['hd'] else "#headList"; two=(lambda e:f"[ff {e}]") if o['ff'] else (lambda e:f"[f0 [f0 {e}]]")
    L=(lambda e:f"[ada {e}]") if o['lov'] else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    EQ=f"[#equalsData {two('[f1 h]')} {two('z')}]"
    M={"n":f"(case c (case {EQ} z) z)","false":f"(case (case c {EQ} false) z)","unit":f"(case (case c {EQ} unit) z)"}[o['miss']]
    d=dict(hd="#headList",f0=f"(\\ x (case [#unConstrData x] (\\ _ {H})))",f1=f"(\\ x [{H} (case [#unConstrData x] (\\ _ #tailList))])",ff="(\\ x [f0 [f0 x]])",
      ada="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if o['lov'] else "[#lookupCoin $ $]",
      find=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {M}) (case t [s s])] (case c [f1 h] v)))])")
    dat="datum" if o['dl'] else "[f0 [f1 purpose]]"; cre="[f0 datum]" if o['dl'] else two("[f1 purpose]")
    def at(i,b,extra=""):
        s=(f"ada {d['ada']} " if o['adapos']==i else "")+(f"find {d['find']} " if o['findpos']==i else "")+extra
        return f"(let ({s}) {b})" if s else b
    X=f"[#lessThanEqualsInteger [#unIData {two('[f0 range]')}] [#unIData [f1 {dat}]]]"
    W=f"(case (case tag (case ins (\\ _ #tailList)) {X}) (case fields [find (\\ o (case [funded {L('o')}] red [f0 o]))] {o['fall']}))"
    S=f"(case signers [find (\\ x x) {cre} true])"
    if o['chk']=="cons": A=f"[f0 {W}]"; Bx=f"[#constrData {o['zero']} [#mkCons {S} nil]]"
    else: A=f"(case [#unConstrData [f0 {W}]] (\\ q (case q {H} #listData)))"; Bx=S
    b=f"(case [#equalsData {Bx} {A}] unit)" if o['swap'] else f"(case [#equalsData {A} {Bx}] unit)"
    b=at(6,b,f"funded [#lessThanEqualsInteger {L('(case ins [find f0 [f0 purpose] false])')}]")
    if o['dl']: b=f"(let (datum [f0 [f1 purpose]]) {b})"
    b=at(5,b); b=f"(case [#dropList 7 ins] (\\ range signers {b}))"
    b=at(4,b); b=f"(case [#unConstrData {'[f0 ctx]' if o['ctx'] else 'tx'}] (\\ z ins {b}))"
    b=at(3,b); b=f"(case [#unConstrData red] (\\ tag fields {b}))"
    b=at(2,b); b=f"(case more (\\ purpose nil {b}))"
    b=at(1,b); b=f"(case (case [#unConstrData ctx] (\\ _ #tailList)) (\\ red more {b}))" if o['ctx'] else f"(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more {b}))))"
    return f"(\\ ctx (let ({' '.join(n+' '+d[n] for n in order)}) {b}))"
DEP=dict(hd=(),f0=("hd",),f1=("hd",),ff=("f0",),ada=(),find=("f0","f1","ff"))
def do(vs):
    o=dict(zip(OPT,vs))
    if o['chk']=="ld" and o['zero']=="0": return None
    if o['lov'] and o['adapos']==0 and 0: return None
    names=(["hd"] if o['hd'] else [])+["f0","f1"]+(["ff"] if o['ff'] else [])+(["ada"] if o['adapos']==0 else [])+(["find"] if o['findpos']==0 else [])
    rt=None; best=None
    for p in itertools.permutations(names):
        if any(q in names and p.index(q)>p.index(n) for n in names for q in (DEP[n] if not(n=="ada" and o['lov']) else ("f1",))): continue
        s=build(o,p); t=named(uplc.parse(s))
        if rt is None: rt=runtime(comp(t))
        if rt is None: return ("FAIL",o)
        b=bitsof(t); v=award(b,rt)
        if best is None or v<best[0]: best=(v,b,round(rt,1),{k:x for k,x in o.items() if x not in (0,"")},' '.join(p),s)
    return best
if __name__=="__main__":
    import multiprocessing as mp
    with mp.get_context("fork").Pool(3) as P_: R=[r for r in P_.imap_unordered(do,itertools.product(*OPT.values()),chunksize=16) if r]
    F=[r for r in R if r[0]=="FAIL"]; R=sorted((r for r in R if r[0]!="FAIL"),key=lambda r:r[0]); print(len(R),"valid",len(F),"fail")
    S=suite(400,5)
    for r in R[:10]:
        f=comp(named(uplc.parse(r[5]))); print(f"{r[0]:.1f}",*r[1:5],'diffs',sum(allowed(f,c)!=w for c,w in S))
    print("smallest"); [print(f"{r[0]:.1f}",*r[1:5]) for r in sorted(R,key=lambda r:r[1])[:4]]
    open("candidates/lead-b/zero-best.src","w").write(R[0][5]+"\n")
