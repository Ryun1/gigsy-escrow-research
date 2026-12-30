"""e1/e2 shape: free combinations of spellings, exact price. Target 12,727."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
OPT=dict(chk=("build","ld"),nil=("nil","rest"),sig=("in","swap"),dlv=("hd","case"),top=("lam","case"),ret=("idfn","unit"),opt_=("in","out"),late=("LE","LT"),val=("fn",),lockret=("err","apply"),fin=("a","b"),dr=("own","top"))
def prog(o):
    cond="(case [#equalsData a w] false [#lessThanEqualsInteger (case money value) (case p value)])"
    pay=f"(case [#tailList txr] [search [u (\\ a p {cond})]])"
    B="[#constrData tag [#mkCons poster nil]]" if o['nil']=="nil" else "[#constrData tag [#mkCons poster rest]]"
    if o['nil']=="rest" and o['chk']=="ld": return None
    C=f"(case [#equalsData {B} [first w]] {{}})" if o['chk']=="build" else "(case [#equalsData poster (case [#unConstrData [first w]] (\\ ct (case ct #headList #listData)))] {})"
    aw=C.replace("{}",pay if o['nil']=="nil" else f"[{pay} rest]"); A=f"(case fields (\\ w {'rest ' if o['nil']=='rest' else ''}{aw}))"
    dl="[#headList dl]"; st="[first [first [first range]]]"
    L=f"(case [#lessThanEqualsInteger [#unIData {st}] [#unIData {dl}]] fields)"
    if o['dlv']=="case": L=f"(case dl (\\ d _ {L.replace(dl,'d')}))"
    if o['late']=="LT": L=f"(case fields error [#lessThanInteger [#unIData {dl}] [#unIData {st}]])" if o['dlv']=="hd" else None
    if L is None: return None
    R=f"(case [#unConstrData red] (\\ tag fields (case tag {A} {L})))"
    own=f"(case {R} error lock)"
    SIG="(case sg [search [#equalsData poster]])"
    if o['ret']=="unit": return None
    X=f"[{SIG} {own}]" if o['sig']=="in" else f"[(case {R} error {SIG}) lock]"
    inner=f"(case [#dropList 6 txr] (\\ range sg {X}))"
    if o['lockret']=="apply":
        if o['sig']!="in": return None
        inner=f"[(case [#dropList 6 txr] (\\ range sg (case {R} error {SIG}))) lock]"
    D=f"(case opt [u [u (\\ poster dl nil _ {inner})]])"
    walk=lambda d:f"[start (\\ s [u (\\ r res (case res [u [u (\\ lock _ money _ tl (case [#equalsData r own] [(\\ z (case [#equalsData z lock] z)) (case tl [s s])] {d}))]]))]) ins]"
    top=f"[(\\ _ unit) {walk(D)}]" if o['top']=="lam" else None
    if top is None: return None
    if o['dr']=="top": # open the datum once, outside the walk
        top=f"(case opt [u [u (\\ poster dl nil _ [(\\ _ unit) {walk(inner)}])]])"
    if o['opt_']=="out": top=top.replace("(\\ range sg ","(\\ range sg ") 
    K1=f"[u (\\ own opt _ {top})]"
    return f"[u [u (\\ ins txr rem (case rem (\\ red more (case more {K1}))))]]"
DEF=[("u","(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"),("first","[u (\\ a _ a)]"),("start","(\\ p raw (case [#unListData raw] [p p]))"),("search","(\\ g [start (\\ s h t (case [g h] (case t [s s]) (\\ _ r r)))])"),("value","(\\ v _ [#lookupCoin $ $ [#unValueData v]])")]
seen={}
for vs in itertools.product(*OPT.values()):
    o=dict(zip(OPT,vs)); b=prog(o)
    if b is None: continue
    for n,d in reversed(DEF): b=f"[(\\ {n} {b}) {d}]"
    if b in seen: continue
    try: t=named(uplc.parse(b)); rt=runtime(comp(t))
    except Exception as e: seen[b]=(9e9,repr(e)[:70],0,vs); continue
    seen[b]=(9e8,'fail',0,vs) if rt is None else (award(bitsof(t),rt),bitsof(t),round(rt,1),{k:v for k,v in o.items() if v!=OPT[k][0]})
for b,r in sorted(seen.items(),key=lambda x:x[1][0])[:10]: print(r)
