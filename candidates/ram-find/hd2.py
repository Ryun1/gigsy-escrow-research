"""12,769 design (n2-cleanroom + orch search helper + r2-super): let orders, grouping and free spellings, including alignment. Target 1719 bits at rt<=3179."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
W="record"
def main(o):
    eq=lambda a,b,f: f"[#equalsData {b} {a}]" if f else f"[#equalsData {a} {b}]"
    ls=o['ls'] # list start
    G="[u (\\ a r (case [#equalsData a w] false [#lessThanEqualsInteger (case or lov) (case r lov)]))]"
    PAY=f"(case (case [#tailList txr] [search {G}]) rest)"
    AW=f"(case fields (\\ w rest (case [#equalsData [#constrData tag [#mkCons creator rest]] [fst w]] {PAY})))"
    LATE="(case [#lessThanEqualsInteger [#unIData [fst [fst [fst range]]]] [#unIData [#headList dl]]] fields)"
    CHK=f"(case (case [#unConstrData red] (\\ tag fields (case tag {AW} {LATE}))) error cred)"
    INW=f"[walk (\\ s [u (\\ ref r2 (case r2 [u [u (\\ cred _ or _ t (case [#equalsData ref own] [(\\ z (case [#equalsData z cred] z)) (case t [s s])] {CHK}))]]))]) ins]"
    SIG="(case sg [search [#equalsData creator]])"
    if o['fin']==0: F=f"[(\\ _ {SIG}) {INW}]"
    else: F=f"(case {SIG} [(\\ _ unit) {INW}])"
    b=f"(case [#dropList 6 txr] (\\ range sg {F}))"
    b=f"(case opt [u [u (\\ creator dl _ _ {b})]])"
    b=f"(case more [u (\\ own opt _ {b})])"
    return f"[u [u (\\ ins txr rem (case rem (\\ red more {b})))]]"
DEF=dict(lov="(\\ v _ [#lookupCoin $ $ [#unValueData v]])",u="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))",walk="(\\ f raw (case [#unListData raw] [f f]))",
 search="(\\ g [walk (\\ s h t (case [g h] (case t [s s]) (\\ _ unit)))])",fst="[u (\\ a _ a)]")
DEP=dict(lov=(),u=(),walk=(),search=("walk",),fst=("u",))
def progs():
    N=list(DEF)
    for p in itertools.permutations(N):
        if any(p.index(d)>p.index(n) for n in N for d in DEP[n]): continue
        # group consecutive independent lets into one multi-arg application (changes where the constants land)
        for cuts in itertools.product((0,1),repeat=4):
            gs=[[p[0]]]
            for n,c in zip(p[1:],cuts):
                if c and not any(d in gs[-1] for d in DEP[n]): gs[-1].append(n)
                elif c: break
                else: gs.append([n])
            else:
                b=main(dict(ls=0,fin=0))
                for g in reversed(gs): b="["+f"(\\ {' '.join(g)} {b}) "+" ".join(DEF[n] for n in g)+"]"
                yield p,cuts,b
if __name__=="__main__":
    R=[]
    for p,c,s in progs():
        t=named(uplc.parse(s)); rt=runtime(comp(t)); 
        if rt is None: print("FAIL",p); break
        b=bitsof(t); R.append((award(b,rt),b,round(rt,1),p,c,s))
    R.sort(key=lambda r:(r[0],r[1])); print(len(R)); [print(*r[:5]) for r in R[:5]]; print(sorted({(r[1]) for r in R}),min(r[2] for r in R))
    open('candidates/lead-b/hd-best.src','w').write(R[0][5]+"\n")
