"""rf0's three-loop exact design in named form, with structural choices swept. bits/8+3 bytes, so 1751 -> 221, 1743 -> 220."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
OPT=dict(sig=("outer","cred","ins","res","seq"),fst=("let","chain","open"),lov=("fn","ada","adain"),chk=("cons","ld"),out=("false","mark","dup"),red=("hit","early","mid"),lets=(0,1,2,3,4,5),drop=("case","ctx"),z=("lam","part"))
def build(o):
    F=o['fst']; first="first"
    R3={"let":"[first [first [first range]]]","chain":"[u [u [u (\\ a _ _ _ a)]] range]","open":"[u [u [u (\\ a _ _ _ a)]] range]"}[F]
    LOV="(\\ r [#lookupCoin $ $ [#unValueData [#headList r]]])" if o['lov']=="fn" else "[#lookupCoin $ $]"
    L=(lambda r:f"[lov {r}]") if o['lov']=="fn" else (lambda r:f"[lov [#unValueData [#headList {r}]]]")
    LE=f"[#lessThanEqualsInteger {L('rest')} {L('r')}]"
    W="w" if F!="open" else "[#headList fields]"
    Q={"false":f"(case [#equalsData addr {W}] false {LE})","mark":f"[#equalsData (case {LE} red addr) {W}]","dup":None}[o['out']]
    if Q: BODY=f"(case {Q} [loop s] (\\ _ e))"
    else: BODY=f"(case [#equalsData addr {W}] [loop s] (case {LE} [loop s] (\\ _ e)))"
    OUT=f"[loop (\\ s [u (\\ addr r {BODY})]) [#unListData (case txr (\\ _ #headList))]]"
    WC={"let":"[first w]","chain":"wc","open":"wc"}[F]
    if o['chk']=="cons": E=f"[#equalsData [#constrData tag [#mkCons creator e]] {WC}]"
    else: E=f"[#equalsData creator (case [#unConstrData {WC}] (\\ t (case t #headList #listData)))]"
    A=f"(case {E} {OUT})"
    A={"let":f"(case fields (\\ w e {A}))","chain":f"(case fields (\\ w e [u (\\ wc _ {A}) w]))","open":f"(case fields [u (\\ wc _ e {A})])"}[F]
    X=f"[#lessThanEqualsInteger [#unIData {R3}] [#unIData [#headList dl]]]"
    D=f"(case tag {A} (case {X} fields))"
    if o['red']=="hit": D=f"(case [#unConstrData red] (\\ tag fields {D}))"
    SIGL="[#unListData [#headList sg]]"; SIG=lambda h:f"[loop (\\ s sig (case [#equalsData creator sig] [loop s] {h})) {SIGL}]"
    ret="cred"
    if o['z']=="part": ret="[#equalsData cred]"
    P=o['sig']
    if P=="cred": ret=SIG(f"(\\ _ {ret})")
    if P=="res": D=SIG(f"(\\ _ {D})")
    H=f"(case {D} error {ret})"
    CMP="(\\ z (case [#equalsData z cred] z))" if o['z']=="lam" else "(\\ z (case [z cred] z))"
    LST="[#unListData ins]" if P!="ins" else f"[#unListData {SIG('(' + chr(92) + ' _ ins)')}]"
    INP=f"[loop (\\ s [u (\\ ref b (case b [u [u (\\ cred _ rest _ t (case [#equalsData ref own] [{CMP} [loop s t]] {H}))]]))]) {LST}]"
    if P=="outer": M=SIG(f"[(\\ _ _ unit) {INP}]")
    elif P=="seq": M=f"[(\\ _ {SIG('(' + chr(92) + ' _ unit)')}) {INP}]"
    else: M=f"[(\\ _ unit) {INP}]"
    M=f"(case [#dropList 6 txr] (\\ range sg {M}))"
    if o['red']=="mid": M=f"(case [#unConstrData red] (\\ tag fields {M}))"
    M=f"(case more [u (\\ own dt _ (case dt [u [u (\\ creator dl _ _ {M})]]))])"
    if o['red']=="early": M=f"(case [#unConstrData red] (\\ tag fields {M}))"
    M=f"(case ctxr (\\ red more {M}))"
    K=f"(\\ ins txr ctxr {M})"; FD="[u (\\ a _ a)]"; LP="(\\ f l (case l [f f]))"
    i=o['lets']; ls=[("loop",LP),("lov",LOV)]+([("first",FD)] if F=="let" else [])
    perms=list(itertools.permutations(ls)); 
    if i>=len(perms): return None
    b=f"[u [u {K}]]"
    for n,v in reversed(perms[i]): b=f"(let ({n} {v}) {b})"
    return f"(let (u (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) {b})"
def do(vs):
    o=dict(zip(OPT,vs))
    if o['drop']!="case" or o['lov']=="adain": return None
    s=build(o)
    if s is None: return None
    try: t=named(uplc.parse(s)); rt=runtime(comp(t))
    except Exception as e: return ("FAIL",repr(e)[:80],o)
    if rt is None: return ("FAIL","rt",o)
    b=bitsof(t); return (award(b,rt),b,round(rt,1),{k:v for k,v in o.items() if v!=OPT[k][0]},s)
if __name__=="__main__":
    import multiprocessing as mp
    with mp.get_context("fork").Pool(2) as p: R=[r for r in p.imap_unordered(do,itertools.product(*OPT.values()),chunksize=32) if r]
    F=[r for r in R if r[0]=="FAIL"]; R=[r for r in R if r[0]!="FAIL"]; print(len(R),"ok",len(F),"fail",F[:2])
    S=suite(300,5); R.sort(key=lambda r:(r[0],5.5*r[1]+r[2]))
    for r in R[:8]: f=comp(named(uplc.parse(r[4]))); print(f"{r[0]:.1f} smooth {5.5*r[1]+r[2]:.1f}",*r[1:4],'diffs',sum(allowed(f,c)!=w for c,w in S))
    print("smooth, best per option set"); [print(f"{5.5*r[1]+r[2]:.1f}",f"{r[0]:.1f}",*r[1:4]) for r in sorted(R,key=lambda r:5.5*r[1]+r[2])[:14]]
    for k in OPT:
        for v in OPT[k]:
            q=[5.5*r[1]+r[2] for r in R if r[3].get(k,OPT[k][0])==v]
            if q: print(k,v,round(min(q),1),end=" | ")
    open('candidates/ram-find/rf-best.src','w').write(R[0][4]+"\n")
