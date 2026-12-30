"""clean.py: variants of the clean-room design. Named, with every let order and equal-meaning spelling."""
import sys,itertools; sys.path.insert(0,'lab'); import uplc,cost
OPEN="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
VAL="(\\ v _ [#lookupCoin $ $ [#unValueData v]])"
def build(o):
    st=o['style']
    defs={"open":OPEN,"value":VAL,"first":"[open (\\ a _ a)]"}
    E=lambda a,b,f:f"[#equalsData {b} {a}]" if f else f"[#equalsData {a} {b}]"
    if st=="each": defs["each"]="(\\ next list (case list [next next]))"
    if st=="search": defs["search"]="(\\ g raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [g h] (case t [s s]) unit))])"
    if st=="search2": defs["each"]="(\\ next list (case list [next next]))"; defs["search"]="(\\ g raw _ [each (\\ s h t (case [g h] [each s t] unit)) [#unListData raw]])"
    if st=="search3": defs["each"]="(\\ next raw (case [#unListData raw] [next next]))"; defs["search"]="(\\ g raw _ [each (\\ s h t (case [g h] (case t [s s]) unit)) raw])"
    pay=lambda no,yes:f"[open (\\ a p (case (case {E('a','win',o['e1'])} false [#lessThanEqualsInteger (case money value) (case p value)]) {no} {yes}))]"
    build_="[#constrData tag [#mkCons poster extra]]"
    if st=="each": payout=f"[each (\\ s {pay('[each s]','(\\ _ extra)')}) [#unListData (case txr (\\ _ #headList))]]"
    else: payout=f"(case (case [#tailList txr] [search [open (\\ a p (case {E('a','win',o['e1'])} false [#lessThanEqualsInteger (case money value) (case p value)]))]]) extra)"
    award=f"(case fields (\\ win extra (case {E(build_,'[first win]',o['e2'])} {payout})))"
    refund="(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] fields)"
    chk=f"(case (case [#unConstrData red] (\\ tag fields (case tag {award} {refund}))) error lock)"
    loop1="[each s tl]" if st in("each","search2") else "(case tl [s s])"
    body=f"(\\ s [open (\\ r res (case res [open [open (\\ lock _ money _ tl (case {E('r','own',o['e3'])} [(\\ z (case {E('z','lock',o['e4'])} z)) {loop1}] {chk}))]]))])"
    walk={"each":f"[each {body} [#unListData ins]]","search2":f"[each {body} [#unListData ins]]","search3":f"[each {body} ins]","search":f"[(\\ w (case [#unListData ins] [w w])) {body}]"}[st]
    if st=="each": inner=f"[each (\\ s h (case {E('poster','h',o['e5'])} [each s] [(\\ _ _ unit) {walk}])) [#unListData [#headList sg]]]"
    else:
        sig="(case sg [search [#equalsData poster]])"
        inner=f"[(\\ _ {sig}) {walk}]" if o['seq']==0 else f"(case {sig} (case {walk} unit unit))" if o['seq']==1 else f"(case {sig} [(\\ _ unit) {walk}])"
    b=f"(case [#dropList 6 txr] (\\ range sg {inner}))"
    b=f"[open [open (\\ ins txr rem (case rem (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ {b})]]))]))))]]"
    for n in reversed(o['order']): b=f"[(\\ {n} {b}) {defs[n]}]"
    return b
def orders(st):
    names={"each":["open","value","first","each"],"search":["open","value","first","search"],"search2":["open","value","first","each","search"],"search3":["open","value","first","each","search"]}[st]
    for p in itertools.permutations(names):
        if p.index("open")<p.index("first") and ("each" not in p or "search" not in p or p.index("each")<p.index("search")): yield p
if __name__=="__main__":
    for st in("each","search","search2","search3"):
        R=[]
        for seq in((0,) if st=="each" else(0,2)):
            for p in orders(st):
                s=build(dict(style=st,seq=seq,order=p,e1=0,e2=0,e3=0,e4=0,e5=0))
                try: r=cost.score(uplc.parse(s)); R.append((r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721,r['bits'],round(r['steps'],1),seq,p,s))
                except Exception as e: R.append((1e9,repr(e)[:90],0,seq,p,s))
        R.sort(key=lambda r:r[0]); print(st,*R[0][:5]); open(f'candidates/orch/clean-{st}.src','w').write(R[0][5]+'\n')
