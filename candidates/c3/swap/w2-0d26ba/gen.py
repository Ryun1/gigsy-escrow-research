"""gen.py: every combination of the structural choices below, priced in one process (no search). Prints the cheapest and writes the picks."""
import sys, json, itertools
from pathlib import Path
R=Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import engine, uplc, tohex
from engine import uncbor
W=R/"candidates/c3/swap/w2-0d26ba"; d=json.loads((R/"lab/c3/work/swap.json").read_text())
score=[[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in d["rows"] if r["scored"]]
O="(\\ k x (case (case [#unConstrData x] #dropList) k))"
def lines(chain,walk,fields,test,end,info,selfs):
    # fields of the datum: names p, and texts N (name), A (amount)
    wrap,N,A={"two":("(case f (\\ p g (case g (\\ n h @))))","n","[#headList h]"),"one":("(case f (\\ p g @))","[#headList g]","(case g (\\ _ #headList))")}[fields]
    Q=f"[#lookupCoin [#unBData p] [#unBData {N}] [#unValueData [#headList v]]]"
    T=f"[#lessThanEqualsInteger [#unIData {A}] {Q}]"
    if walk=="hit":
        if test=="pick": X=f"[#equalsData a {wrap.replace('@',f'(case {T} p m)')}]"
        elif test=="first": X=f"(case {wrap.replace('@',T)} false [#equalsData a m])"
        else: X=f"(case [#equalsData a m] false {wrap.replace('@',T)})"
    else: X={"pick":f"[#equalsData a (case {T} p m)]","first":f"(case {T} false [#equalsData a m])","false":f"(case [#equalsData a m] false {T})"}[test]
    left=2 if info=="head" else 3
    if chain!="out" and end=="choose": return None
    pre="\\ "+"_ "*left; un="" if chain!="out" else pre
    M="[#unMapData [#headList [#dropList 8 t]]]"
    hit={"unit":f"({un}unit)" if un else "unit","tail":f"({un}[#dropList 6])" if un else "[#dropList 6]","choose":f"({pre[:-2]}[(case {M} (\\ _ #chooseList)) unit])"}[end]
    U="(case t (\\ _ #headList))" if end!="tail" else "outs"
    miss={"first":"(case r [s s])","last":"[(case r s) s]","omega":"(case r [s s])","list":"[s s]"}[selfs]
    if selfs=="list": hit=hit.replace("(\\ ","(\\ _ ",1) if hit.startswith("(\\") else f"(\\ _ {hit})"
    body=f"(case {X} {miss} {hit})"
    def datum(k): return f"[o [o [o {k}]] (case i (\\ _ #headList))]" if info=="head" else f"(case [#tailList i] [o [o [o {k}]]])"
    w=lambda b: wrap.replace("@",b) if walk=="now" else b
    if chain=="in": body=datum(f"(\\ m f {'_ '*left}{w(body)})")
    if chain=="maker":   # the datum as a function: which address would this output have to be at?
        if test!="pick": return None
        E=f"(case {T} p m)"; E=datum(f"(\\ m f {'_ '*left}{wrap.replace('@',E)})")
        if walk=="now": return None
        body=f"(case [#equalsData a {E}] {miss} {hit})"
    rr="" if selfs=="list" else " r"
    L={"first":f"[(\\ s (case [#unListData {U}] [s s])) (\\ s [o (\\ a v{rr} {body})])]",
       "last":f"[(\\ s [(case [#unListData {U}] s) s]) [o (\\ a v r s {body})]]",
       "omega":f"(case [#unListData {U}] [(\\ s [s s]) (\\ s [o (\\ a v r {body})])])",
       "list":f"[(\\ s [s s [#unListData {U}]]) (\\ s l (case l [o (\\ a v {body})]))]"}[selfs]
    if chain=="out": L=datum(f"(\\ m f {w(L)})")
    if end=="tail": B=f"(case [#tailList [#unMapData [#headList (case [#tailList t] (\\ outs {L}))]]] error unit)"
    elif end=="unit": B=f"(case [#tailList {M}] error {L})"
    else: B=L
    return f"[(\\ o [o [o (\\ _ t i {B})]]) {O}]"
opts=dict(chain=["out","in","maker"],walk=["now","hit"],fields=["two","one"],test=["false","pick","first"],end=["unit","tail","choose"],info=["head","tail"],selfs=["first","last","omega","list"])
if __name__=="__main__":
    out={}
    for c in itertools.product(*opts.values()):
        s=lines(*c)
        if s is None: continue
        f=W/"tmp.hex"; f.write_text(tohex.tohex(s)+"\n"); p=engine.Program(str(f)); r=engine.score(p,score)
        out[c]=(r["award"] if r else 10**9,p.bits,r["steps"] if r else 0,s)
    seen={}
    for c,(a,b,st,s) in sorted(out.items(),key=lambda x:(x[1][0],x[1][1])): print(a,b,st,*c)
    json.dump([[*c,*v] for c,v in out.items()],open(W/"gen.json","w"))
