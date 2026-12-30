"""ramosn 12,701 loop (walker hands itself on after head and tail) x our inlined searches (g1). Target 12,573."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
O="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"; F="[open (\\ a _ a)]"; W="(\\ f raw [(case [#unListData raw] f) f])"; V="(\\ v _ [#lookupCoin $ $ [#unValueData v]])"
NEXT="[(case t s) s]"
S="(\\ g [walk (\\ h t s (case [g h] [(case t s) s] (\\ _ unit)))])"
OPT=dict(sig=("fn","inline-in","inline-out","fn-in"),out=("fn","inline"),chk=("ld","build","hash"),first=("top","late","none"),val=("top","late"),ref=("joint","split"),opts=("out","in"),tail=("err","free"))
def prog(o):
    C=lambda:"(case [#equalsData a win] false [#lessThanEqualsInteger (case money value) (case p value)])"
    fs=lambda x:f"[first {x}]" if o['first']!="none" else f"[open (\\ a _ a) {x}]"
    if o['first']=="none" and o['ref']!="joint" : return None
    chk={"ld":f"[#equalsData poster (case [#unConstrData {fs('win')}] (\\ ct (case ct #headList #listData)))]","build":f"[#equalsData [#constrData tag [#mkCons poster rest]] {fs('win')}]","hash":f"[#equalsData poster {fs(fs('win'))}]"}[o['chk']]
    find=f"[search [open (\\ a p {C()})]]" if o['out']=="fn" else f"[walk [open (\\ a p t s (case {C()} {NEXT} (\\ _ unit)))]]"
    # build form uses rest as the empty list, which also forces the award's field list to end there
    rest="{X}" if (o['chk']=="build" or o['tail']=="free") else "(case rest error {X})"
    if o['chk']=="build" and o['tail']=="err": return None
    late=f"[#lessThanEqualsInteger [#unIData {fs(fs(fs('range')))}] [#unIData [#headList dl]]]"
    aw=rest.replace("{X}",f"(case {chk} {find})")
    if o['ref']=="joint": A=f"(case [#unConstrData red] (\\ tag fields (case (case tag [#tailList txr] {late}) (case fields (\\ win rest {aw}) unit))))"
    else: A=f"(case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ win rest (case [#tailList txr] {aw}))) (case {late} fields unit))))"
    act=f"(case {A} lock)"
    if o['ref']=="split": act=f"[(\\ _ lock) {A}]"
    if o['sig']=="inline-in": act=f"(case sg [walk (\\ h t s (case [#equalsData poster h] {NEXT} (\\ _ {act})))])"
    if o['sig']=="fn-in": act=f"(case (case sg [search [#equalsData poster]]) {act})"
    if o['sig'] in("inline-in","fn-in"): act=f"(case [#dropList 6 txr] (\\ range sg {act}))"
    if o['opts']=="in":
        if o['sig'] not in("inline-in","fn-in"): return None
        act=f"(case opt [open [open (\\ poster dl _ _ {act})]])"
    w=f"[walk [open (\\ r res (case res [open [open (\\ lock _ money _ t s (case [#equalsData r own] [(\\ z (case [#equalsData z lock] z)) {NEXT}] {act}))]]))] ins]"
    if o['sig']=="fn": w=f"(case [#dropList 6 txr] (\\ range sg [(\\ _ (case sg [search [#equalsData poster]])) {w}]))"
    elif o['sig']=="inline-out": w=f"(case [#dropList 6 txr] (\\ range sg (case sg [walk (\\ h t s (case [#equalsData poster h] {NEXT} (\\ _ [(\\ _ unit) {w}])))])))"
    else: w=f"[(\\ _ unit) {w}]"
    if o['opts']=="out": w=f"(case opt [open [open (\\ poster dl _ _ {w})]])"
    b=f"(case rem (\\ red more (case more [open (\\ own opt _ {w})])))"
    if o['first']=="late": b=f"[(\\ first {b}) {F}]"
    if o['val']=="late": b=f"[(\\ value {b}) {V}]"
    return f"[open [open (\\ ins txr rem {b})]]"
def lays(o,b):
    D=[("value",V)] if o['val']=="top" else []
    D+=[("walk",W)]; L2=[]
    if o['first']=="top": L2.append(("first",F))
    if o['sig'] in("fn","fn-in") or o['out']=="fn": L2.append(("search",S))
    def wrap(gs,b):
        for g in reversed(gs):
            for n,_ in reversed(g): b=f"(\\ {n} {b})"
            b="["+b+" "+" ".join(d for _,d in g)+"]"
        return b
    A=[("open",O)]
    for p in itertools.permutations(D+L2):
        for k in range(len(p)+1):
            gs=[A]+([list(p[:k])] if k else [])+[[x] for x in p[k:]]
            yield gs,wrap(gs,b); 
            if k and k<len(p): yield 0,wrap([A]+[[x] for x in p[:k]]+[list(p[k:])],b)
    f=[x for x in D]; 
    for r in range(1,len(f)+1):
        for q in itertools.permutations(f,r):
            restd=[x for x in D+L2 if x not in q]
            for p in itertools.permutations(restd): yield 1,wrap([A+list(q)]+([list(p)] if p else []),b); yield 2,wrap([list(q)+A]+[[x] for x in p],b)
def closed(t,b=()):
    k=t[0]
    if k=="v": return t[1] in b
    if k=="l": return closed(t[2],b+(t[1],))
    if k=="a": return closed(t[1],b) and closed(t[2],b)
    if k in("f","z"): return closed(t[1],b)
    if k=="c": return closed(t[1],b) and all(closed(x,b) for x in t[2])
    return True
if __name__=="__main__":
    R=[]
    for vs in itertools.product(*OPT.values()):
        o=dict(zip(OPT,vs)); b=prog(o)
        if b is None: continue
        best=None
        for g,s in lays(o,b):
            try: t=named(uplc.parse(s))
            except Exception as e: continue
            if not closed(t): continue
            n=bitsof(t)
            if best is None or n<best[0]: best=(n,s,t)
        if not best: continue
        try: rt=runtime(comp(best[2]))
        except Exception as e: rt=None
        if rt: R.append((award(best[0],rt),best[0],round(rt,1),vs,best[1]))
    R.sort(key=lambda r:r[0]); print(len(R),list(OPT))
    seen=set()
    for r in R[:14]: print(round(r[0],1),*r[1:4])
    for c in("ld","build","hash"):
        q=next((r for r in R if r[3][2]==c),None)
        if q: print(c,round(q[0],1),*q[1:4]); open(f"candidates/lead-b/mix-{c}.src","w").write(q[4]+"\n")
