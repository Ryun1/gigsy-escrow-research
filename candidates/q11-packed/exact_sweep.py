"""Joint sweep of structural options around 217: refund fallback, context opening, shared accessors, helper forms, let packing."""
import sys, itertools, multiprocessing as mp
sys.path.insert(0,'candidates/auto')
sys.path.insert(0,'candidates/auto')
from core import *
OPT=dict(ctx=(0,1), fall=("purpose","own"), held=("funded","own"), lov=(0,1), ff=("","c","w","r","cw","cr","wr","cwr"), hd=(0,1), miss=(0,1), dl=(0,1),
         f1=(0,1,2), sig=(0,), pack=(0,1), inl=(0,))
def build(o, order):
    H="hd" if o['hd'] else "#headList"
    two=lambda u:(lambda e:f"[ff {e}]") if u in o['ff'] else (lambda e:f"[f0 [f0 {e}]]")
    L=(lambda e:f"[ada {e}]") if o['lov'] else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    EQ=f"[#equalsData {two('c')('[f1 h]')} {two('c')('z')}]"
    M=f"(case (case c {EQ} false) z)" if o['miss'] else f"(case c (case {EQ} z) z)"
    F1={0:f"(\\ x [{H} (case [#unConstrData x] (\\ _ #tailList))])",1:f"(\\ x (case [#unConstrData x] (\\ _ l (case l (\\ _ {H})))))",2:f"(\\ x (case (case [#unConstrData x] (\\ _ #tailList)) (\\ h _ h)))"}[o['f1']]
    d=dict(hd="#headList",f0=f"(\\ x (case [#unConstrData x] (\\ _ {H})))",f1=F1,ff="(\\ x [f0 [f0 x]])",
      ada="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if o['lov'] else "[#lookupCoin $ $]",
      find=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {M}) (case t [s s])] (case c [f1 h] v)))])")
    dat="datum" if o['dl'] else "[f0 [f1 purpose]]"; cre="[f0 datum]" if o['dl'] else two('w')("[f1 purpose]")
    X="(case ins [find f0 [f0 purpose] false])"
    mark="datum" if o['dl'] else "red"
    LE="#lessThanEqualsInteger"
    fall=o['fall']
    if o['held']=="own": K=f"(\\ o (case [{LE} {L('own')} {L('o')}] {mark} [f0 o]))"; hold=("own",X)
    else: K=f"(\\ o (case [funded {L('o')}] {mark} [f0 o]))"; hold=("funded",f"[{LE} {L(X)}]")
    early=f"[{LE} [#unIData {two('r')('[f0 range]')}] [#unIData [f1 {dat}]]]"
    W=f"(case (case tag (case ins (\\ _ #tailList)) {early}) (case fields [find {K}] {fall}))"
    S=f"(case signers [find (\\ x x) {cre} true])"
    G=lambda w:f"(case [#unConstrData [f0 {w}]] (\\ t (case t {H} #listData)))"
    W2=G(W)
    e=f"[#equalsData {W2} {S}]" if not o['sig'] else f"[#equalsData {S} {W2}]"
    b=f"(case {e} unit)"
    lets=([("datum","[f0 [f1 purpose]]")] if o['dl'] else [])+[hold]
    b=f"(let ({' '.join(a+' '+c for a,c in lets)}) {b})"
    b=f"(case [#dropList 7 ins] (\\ range signers {b}))"
    tx="[f0 ctx]" if o['ctx'] else "tx"
    b=f"(case [#unConstrData {tx}] (\\ _ ins {b}))"
    if o['inl']: b=b.replace("(case tag ","(case tag ")
    b=f"(case [#unConstrData red] (\\ tag fields {b}))"
    b=f"(case more (\\ purpose _ {b}))"
    b=f"(case (case [#unConstrData ctx] (\\ _ #tailList)) (\\ red more {b}))" if o['ctx'] else f"(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more {b}))))"
    if o['pack']:
        q=order[-2:]; a=order[:-2]
        if any(x in d[y] for x in q for y in q if x!=y): return None
        return f"(\\ ctx (let ({' '.join(n+' '+d[n] for n in a)}) (letc ({' '.join(n+' '+d[n] for n in q)}) {b})))"
    return f"(\\ ctx (let ({' '.join(n+' '+d[n] for n in order)}) {b}))"
DEP=dict(hd=(),f0=("hd",),f1=("hd",),ff=("f0",),ada=("f1",),find=("f0","f1","ff"))
def do(vs):
    o=dict(zip(OPT,vs))
    if o['held']=="funded" and o['fall']=="own": return None
    if o['held']=="own" and o['fall']!="own": return None   # else the refund skips nothing, but own is unused: same as funded
    if o['inl']: return None
    if not o['dl'] and 'w' not in o['ff'] and 'r' in o['ff'] and 0: return None
    names=(["hd"] if o['hd'] else [])+["f0","f1"]+(["ff"] if o['ff'] else [])+["ada","find"]; rt=None; best=None
    for p in itertools.permutations(names):
        if any(q in names and p.index(q)>p.index(n) for n in names for q in DEP[n] if not (n=="ada" and not o['lov'])): continue
        s=build(o,p)
        if s is None: continue
        t=named(uplc.parse(s))
        if rt is None or o['pack']: rt=runtime(comp(t))
        if rt is None: return ("FAIL",o)
        b=bitsof(t); v=award(b,rt)
        if best is None or v<best[0]: best=(v,b,round(rt,1),{k:x for k,x in o.items() if x not in (0,"")},' '.join(p),s)
    return best
if __name__=="__main__":
    with mp.get_context("fork").Pool(1) as P_: R=[r for r in P_.imap_unordered(do,itertools.product(*OPT.values()),chunksize=16) if r]
    F=[r for r in R if r[0]=="FAIL"]; R=sorted((r for r in R if r[0]!="FAIL"),key=lambda r:r[0]); print(len(R),"valid",len(F),"fail")
    S=suite(400,5)
    for r in R[:14]:
        f=comp(named(uplc.parse(r[5]))); print(f"{r[0]:.1f}",*r[1:5],'diffs',sum(allowed(f,c)!=w for c,w in S))
    print("smallest:"); 
    for r in sorted(R,key=lambda r:r[1])[:6]: print(f"{r[0]:.1f}",*r[1:5])
    print("fastest:"); 
    for r in sorted(R,key=lambda r:r[2])[:4]: print(f"{r[0]:.1f}",*r[1:5])
    open("candidates/q11-packed/exact-sweep-best.src","w").write(R[0][5]+"\n")
