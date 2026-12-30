from m import *
F0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"; ADA="[#lookupCoin $ $]"
CR="(\\ x [f0 [f0 [f1 x]]])"
EARLY="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
OUTS="(case ins (\\ _ #tailList))"
def prog(lets, body, inner):
    return f"""(\\ ctx (let ({lets})
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers
 (let (datum [f0 [f1 purpose]]) {body})))))))))))))))"""
base=f"f0 {F0} f1 {F1} "
LOV=lambda e:f"[ada [#unValueData [f1 {e}]]]"
K="(\\ o (case [funded "+LOV('o')+"] datum [f0 o]))"
if __name__=="__main__":
    m("ref217",Path("candidates/gigsy-217.src").read_text(),save=False)
    # V2: raw entry, loop over l, hit gives l (inputs) or v; nil gives unit; one-lock check last over listData t
    for ell in (0,1):
      for credlet in (0,1):
        L = "(\\ k v c raw _ [(\\ s [s s [#unListData raw]]) (\\ s l (case l (\\ h (case [#equalsData [k h] v] [s s] (\\ _ (case c l v)))) unit))])"
        if ell: L="(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w] unit)) (\\ s h t (case [#equalsData [k h] v] (case t [s s] unit) (case c [#mkCons h t] v)))])"
        C="cred" if credlet else CR; cv="[cred i]" if credlet else "[f0 [f0 [f1 i]]]"
        body=f"""(case (case ins [find f0 [f0 purpose] false]) (\\ i t (let (funded [#lessThanEqualsInteger {LOV('[f1 i]')}])
          (case [#equalsData [f0 [f0 (case (case tag {OUTS} {EARLY}) (case fields [find {K}] purpose))]] (case signers [find (\\ x x) [f0 datum] true])]
            [find {C} {cv} true [#listData t] t]))))"""
        body=body.replace("[#listData t] t]","[#listData t] nil]")
        m(f"v2-{ell}{credlet}",prog(base+(f"cred {CR} " if credlet else "")+f"find {L} ada {ADA}",body,None))
    # V4: find recursive on raw data; own hit runs the search again on the rest by credential and needs unit back
    for credlet in (0,1):
        C="cred" if credlet else CR; cv="[cred h]" if credlet else "[f0 [f0 [f1 h]]]"
        L=f"[(\\ s [s s]) (\\ s k v c raw _ (case [#unListData raw] (\\ h t (case [#equalsData [k h] v] [s s k v c [#listData t] t] (case c (case [s s {C} {cv} true [#listData t] t] [f1 h]) v))) unit))]"
        body=f"""(let (funded [#lessThanEqualsInteger {LOV('(case ins [find f0 [f0 purpose] false])')}]) (case [#equalsData [f0 [f0 (case (case tag {OUTS} {EARLY}) (case fields [find {K}] purpose))]] (case signers [find (\\ x x) [f0 datum] true])] unit))"""
        m(f"v4-{credlet}",prog(base+(f"cred {CR} " if credlet else "")+f"find {L} ada {ADA}",body,None))
    # V4b: same but loop on builtin list with k v c in the loop
        L=f"(\\ k v c raw _ [(\\ s [s s k v c [#unListData raw]]) (\\ s k v c l (case l (\\ h t (case [#equalsData [k h] v] [s s k v c t] (case c (case [s s {C} {cv} true t] [f1 h]) v))) unit))])"
        m(f"v4b-{credlet}",prog(base+(f"cred {CR} " if credlet else "")+f"find {L} ada {ADA}",body,None))
    # V1: loops over builtin lists, hit gives l, Ennyw-like with refund select
    L="(\\ k v [(\\ s [s s]) (\\ s l (case l (\\ h (case [#equalsData [k h] v] [s s] (\\ _ l))) unit))])"
    U=lambda l:f"[#unListData [#headList {l}]]"
    for credlet in (0,1):
        C="cred" if credlet else CR; cv="[cred i]" if credlet else "[f0 [f0 [f1 i]]]"
        body=f"""(case [find f0 [f0 purpose] {U('ins')}] (\\ i t (let (funded [#lessThanEqualsInteger {LOV('[f1 i]')}])
          (case [#equalsData [f0 [f0 (case (case tag {OUTS} {EARLY}) (case fields (\\ w e o _ (case e error (case [find {K} w [#unListData o]] (\\ _ _ w)))) purpose))]] [#headList [find (\\ x x) [f0 datum] {U('signers')}]]]
            [find {C} {cv} t]))))"""
        m(f"v1-{credlet}",prog(base+(f"cred {CR} " if credlet else "")+f"find {L} ada {ADA}",body,None))
