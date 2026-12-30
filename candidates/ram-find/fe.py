"""fe0's search-helper design: helper positions (alignment) times near-tie spellings. 1743 bits -> 220 bytes, 1735 -> 219."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
DEF=dict(value="(\\ v _ [#lookupCoin $ $ [#unValueData v]])",first="[open (\\ a _ a)]",search="(\\ g raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [g h] (case t [s s]) unit))])")
OPT=dict(chk=("cons","ld"),out=("false","mark"),prot=("nil","bool"),pv=range(9),pf=range(9),ps=range(7),grp=(0,1))
def build(o):
    def at(i,b):
        ns=[n for n,p in (("value",o['pv']),("first",o['pf']),("search",o['ps'])) if p==i]
        if o['grp'] and len(ns)>1:
            for n in ns: b=f"(\\ {n} {b})"
            for n in reversed(ns): b=f"[{b} {DEF[n]}]"
            return b
        for n in ns: b=f"[(\\ {n} {b}) {DEF[n]}]"
        return b
    LE="[#lessThanEqualsInteger (case money value) (case p value)]"
    G=f"[open (\\ a p (case [#equalsData a win] false {LE}))]" if o['out']=="false" else f"[open (\\ a p [#equalsData (case {LE} red a) win])]"
    S=f"(case [#tailList txr] [search {G}])"
    E="[#equalsData [#constrData tag [#mkCons poster extra]] [first win]]" if o['chk']=="cons" else "[#equalsData poster (case [#unConstrData [first win]] (\\ t (case t #headList #listData)))]"
    X="[#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]"
    if o['prot']=="nil": aw=f"(case {E} (case {S} extra))"; rf=f"(case {X} fields)"; fin=lambda r:f"(case {r} error lock)"
    else: aw=f"(case {E} (case extra error {S}))"; rf=f"(case fields error {X})"; fin=lambda r:f"(case {r} lock)"
    R=f"(case [#unConstrData red] (\\ tag fields {at(8,f'(case tag (case fields ({chr(92)} win extra {aw})) {rf})')}))"
    H=at(7,fin(R))
    walk=f"[(\\ w (case [#unListData ins] [w w])) (\\ s [open (\\ r res (case res [open [open (\\ lock _ money _ tl (case [#equalsData r own] [(\\ z (case [#equalsData z lock] z)) (case tl [s s])] {H}))]]))])]"
    if o['ps']==6: b=f"[(\\ _ (case sg [search [#equalsData poster]])) {walk}]"
    else: b=f"[(\\ _ (case sg [search [#equalsData poster]])) {walk}]"
    b=at(5,at(6,b)); b=f"(case [#dropList 6 txr] (\\ range sg {b}))"
    b=at(4,b); b=f"(case opt [open [open (\\ poster dl _ _ {b})]])"; b=at(3,b); b=f"(case more [open (\\ own opt _ {b})])"; b=at(2,b)
    b=f"(case rem (\\ red more {b}))"; b=at(1,b); b=f"[open [open (\\ ins txr rem {b})]]"; b=at(0,b)
    return f"[(\\ open {b}) (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))]"
def do(vs):
    o=dict(zip(OPT,vs))
    if o['grp'] and len({o['pv'],o['pf'],o['ps']})==3: return None
    if 6 in (o['pv'],o['pf'],o['ps']) and not o['ps']==5: return None
    try: s=build(o); t=named(uplc.parse(s)); b=bitsof(t)
    except Exception as e: return ("FAIL",repr(e)[:80],o)
    if b>1751: return None
    rt=runtime(comp(t))
    if rt is None: return ("FAIL","rt",o)
    return (award(b,rt),b,round(rt,1),{k:v for k,v in o.items() if v!=OPT[k][0]},s)
if __name__=="__main__":
    import multiprocessing as mp
    with mp.get_context("fork").Pool(2) as p: R=[r for r in p.imap_unordered(do,itertools.product(*OPT.values()),chunksize=16) if r]
    F=[r for r in R if r[0]=="FAIL"]; R=[r for r in R if r[0]!="FAIL"]; print(len(R),"ok",len(F),"fail",F[:1])
    S=suite(300,5); R.sort(key=lambda r:(r[0],5.5*r[1]+r[2]))
    for r in R[:6]: f=comp(named(uplc.parse(r[4]))); print(f"{r[0]:.1f} smooth {5.5*r[1]+r[2]:.1f}",*r[1:4],'diffs',sum(allowed(f,c)!=w for c,w in S))
    for k in ("chk","out","prot"):
        for v in OPT[k]:
            q=[(r[1],r[2]) for r in R if r[3].get(k,OPT[k][0])==v]
            if q: print(k,v,min(q),end=" | ")
    print(); open('candidates/ram-find/fe-best.src','w').write(R[0][4]+"\n")
