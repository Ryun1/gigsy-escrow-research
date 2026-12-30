"""Matrix of unsafe savings on the exact (or hash-only) design. gen.src(val, lock, fin, ret, self, lov) -> source text."""
OUT="(case ins (\\ _ #tailList))"
D="[#unIData [f1 datum]]"
def src(val="L", lock="K", fin="S", ret="V", self="X", lov=0, fb=None, op1=None):
    # val L lookup | C valueContains ; lock K credential | A whole address | O none ; fin S standard | F fused, empty-award hole open
    # ret V flag picks address | N whole element, marker red (extra-field hole) ; self X exact | H hash-only
    N = ret=="N"; noflag = N and lock=="O"
    hdr = ("k raw _ v" if fin=="F" else "k v raw _") if noflag else ("k raw _ v c" if fin=="F" else "k v c raw _")
    z = "[f1 z]" if N else "z"
    E = {"K":f"[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 {z}]]]","A":f"[#equalsData [f0 [f1 h]] [f0 {z}]]"}.get(lock)
    miss = "(case t [s s])" if lock=="O" else f"[(\\ z (case (case c {E} unit) z)) (case t [s s])]"
    find = f"find (\\ {hdr} [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] {miss} {'h' if N else '(case c [f1 h] v)'}))])"
    if fin=="F":
        own = "[(case ins [find f0]) [f0 purpose]"+("" if noflag else " false")+"]"; sig="[(case signers [find (\\ x x)]) [f0 datum]"+("" if noflag else " true")+"]"
    else:
        own = "(case ins [find f0 [f0 purpose]"+("" if noflag else " false")+"])"; sig="(case signers [find (\\ x x) [f0 datum]"+("" if noflag else " true")+"])"
    if N: own=f"[f1 {own}]"
    pre=""
    if val=="C": bind=f"locked [#unValueData [f1 {own}]]"; ok="[#valueContains [#unValueData [f1 o]] locked]"
    elif lov: pre=" lov (\\ x [#lookupCoin $ $ [#unValueData [f1 x]]])"; bind=f"funded [#lessThanEqualsInteger [lov {own}]]"; ok="[funded [lov o]]"
    else: pre=" ada [#lookupCoin $ $]"; bind=f"funded [#lessThanEqualsInteger [ada [#unValueData [f1 {own}]]]]"; ok="[funded [ada [#unValueData [f1 o]]]]"
    key=f"(\\ o (case {ok} red [f0 o]))"
    up=(1 if N else 0)+(0 if self=="X" else 1)   # f0 steps beyond the first on the chosen element
    f=lambda n,x: x if n==0 else f"[f0 {f(n-1,x)}]"
    S = sig if self=="H" else f"[#constrData zero [#mkCons {sig} nil]]"
    if fin=="F":
        aw=f"[find {key}]"
        if noflag: pay=f"(case fields (\\ v _ (case {OUT} [find {key}] ) ) range)".replace(f"[find {key}] )",f"(\\ r u [find {key} r u v]))")
        else: pay=f"(case fields (case {OUT} {aw}) {fb or 'range'})"
        op=op1 or f"(\\ x _ [#lessThanEqualsInteger [#unIData {f(2-up,'x')}] {D}])"
        end=f"(case [(case tag #equalsData {op}) {f(1+up,pay)} {S}] unit)"
    else:
        cons = f"(\\ v _ [find {key} v])" if noflag else f"[find {key}]"
        end=f"(case [#equalsData {f(1+up, f'(case (case tag {OUT} [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] {D}]) (case fields {cons} '+('purpose' if up<2 else 'range')+'))')} {S}] unit)"
    order = pre+" "+find if lov else " "+find+pre
    return f"""(\\ ctx (let (f0 (\\ x (case [#unConstrData x] (\\ _ #headList))) f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))]){order})
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ zero ins (case [#dropList 7 ins] (\\ range signers
 (let (datum [f0 [f1 purpose]] {bind}) {end})))))))))))))))"""
