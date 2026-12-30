"""cr0's design in named form with near-tie choices, sweeping where each helper is bound (alignment and spare bits)."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
OPT=dict(miss=("case","loop"),chk=("cons","ld"),fst=("let","chain","uu","uured"),out=("false","mark"),lovp=(0,1,2,3,4,5),loopp=(0,1,2,3,4,5),fstp=(0,1,2,3,4,5),red=("hit","mid"))
def build(o):
    F=o['fst']; uu=F in("uu","uured"); U2=(lambda k:f"[uu {k}]") if uu else (lambda k:f"[u [u {k}]]")
    R3="[first [first [first range]]]" if F=="let" else f"[u {U2('(' + chr(92) + ' a _ _ _ a)')} range]"
    L=lambda r:f"(case {r} lov)"
    LE=f"[#lessThanEqualsInteger {L('rest')} {L('r')}]"; W="[#headList fields]" if F=="uured" else "w"
    Q=f"(case [#equalsData addr {W}] false {LE})" if o['out']=="false" else f"[#equalsData (case {LE} red addr) {W}]"
    OUT=f"[loop (\\ s [u (\\ addr r (case {Q} [loop s] (\\ _ e)))]) [#unListData (case txr (\\ _ #headList))]]"
    WC="[first w]" if F=="let" else "wc"
    E=f"[#equalsData [#constrData tag [#mkCons creator e]] {WC}]" if o['chk']=="cons" else f"[#equalsData creator (case [#unConstrData {WC}] (\\ t (case t #headList #listData)))]"
    A=f"(case {E} {OUT})"
    A=f"(case fields (\\ w e {A}))" if F=="let" else f"[uu (\\ wc _ e {A}) red]" if F=="uured" else f"(case fields (\\ w e [u (\\ wc _ {A}) w]))"
    X=f"[#lessThanEqualsInteger [#unIData {R3}] [#unIData [#headList dl]]]"
    D=f"(case tag {A} (case {X} fields))"
    if o['red']=="hit": D=f"(case [#unConstrData red] (\\ tag fields {D}))"
    REC="(case t [s s])" if o['miss']=="case" else "[loop s t]"
    INP=f"[loop (\\ s [u (\\ ref b (case b {U2(f'(' + chr(92) + f' cred _ rest _ t (case [#equalsData ref own] [(' + chr(92) + f' z (case [#equalsData z cred] z)) {REC}] (case {D} error cred)))')}))]) [#unListData ins]]"
    M=f"[loop (\\ s sig (case [#equalsData creator sig] [loop s] [(\\ _ _ unit) {INP}])) [#unListData [#headList sg]]]"
    DEF=dict(lov="(\\ v _ [#lookupCoin $ $ [#unValueData v]])",loop="(\\ f l (case l [f f]))",first="[u (\\ a _ a)]")
    ls=[("lov",o['lovp']),("loop",o['loopp'])]+([("first",o['fstp'])] if F=="let" else [])
    def at(i,b):
        for n,p in ls:
            if p==i: b=f"(let ({n} {DEF[n]}) {b})"
        return b
    M=at(5,M); M=f"(case [#dropList 6 txr] (\\ range sg {M}))"; M=at(4,M)
    if o['red']=="mid": M=f"(case [#unConstrData red] (\\ tag fields {M}))"
    M=f"(case dt {U2(f'(' + chr(92) + f' creator dl _ _ {M})')})"; M=at(3,M)
    M=f"(case more [u (\\ own dt _ {M})])"; M=at(2,M); M=f"(case ctxr (\\ red more {M}))"; M=at(1,M)
    b=at(0,U2(f"(\\ ins txr ctxr {M})"))
    if uu: b=f"(let (uu (\\ k [u [u k]])) {b})"
    return f"(let (u (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) {b})"
def do(vs):
    o=dict(zip(OPT,vs))
    if o['fst']!="let" and o['fstp']: return None
    s=build(o); t=named(uplc.parse(s)); rt=runtime(comp(t))
    if rt is None: return ("FAIL",o)
    b=bitsof(t); return (award(b,rt),b,round(rt,1),{k:v for k,v in o.items() if v!=OPT[k][0]},s)
if __name__=="__main__":
    import multiprocessing as mp
    with mp.get_context("fork").Pool(2) as p: R=[r for r in p.imap_unordered(do,itertools.product(*OPT.values()),chunksize=32) if r]
    F=[r for r in R if r[0]=="FAIL"]; R=[r for r in R if r[0]!="FAIL"]; print(len(R),"ok",len(F),"fail",F[:1])
    S=suite(300,5); R.sort(key=lambda r:(r[0],5.5*r[1]+r[2]))
    for r in R[:8]: f=comp(named(uplc.parse(r[4]))); print(f"{r[0]:.1f} smooth {5.5*r[1]+r[2]:.1f}",*r[1:4],'diffs',sum(allowed(f,c)!=w for c,w in S))
    for k in OPT:
        for v in OPT[k]:
            q=[(5.5*r[1]+r[2],r[1],r[2]) for r in R if r[3].get(k,OPT[k][0])==v]
            if q: print(k,v,*[round(x,1) for x in min(q)],end=" | ")
    print(); print("fewest bits",*[(r[1],r[2],r[3]) for r in sorted(R,key=lambda r:(r[1],r[2]))[:3]])
    open('candidates/ram-find/cr-best.src','w').write(R[0][4]+"\n")
