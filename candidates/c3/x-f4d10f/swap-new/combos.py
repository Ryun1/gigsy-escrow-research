"""combos.py: hand-made combinations around the guard (one redeemer checked while an element is picked)"""
import itertools, sys
from pathlib import Path
H=Path(__file__).parent; sys.path.insert(0,str(H)); import px
sys.path.insert(0,str(px.R/"lab/r2")); import tohex
from mk import O,E0
out=[]
for chain,fields,guard,pick,selfs in itertools.product(("out","in"),("two","one"),("amt","val","name","outs"),("false","maker"),("omega","last","list")):
    hd=lambda l,w: f"(case {l} {E0})" if guard==w else f"[#headList {l}]"
    if fields=="two":
        if guard=="name": continue
        wrap,N,A="(case f (\\ p g (case g (\\ n h @))))","n",hd("h","amt")
    else:
        if guard=="amt": continue
        wrap,N,A="(case f (\\ p g @))",hd("g","name"),"(case g (\\ _ #headList))"
    T=f"[#lessThanEqualsInteger [#unIData {A}] [#lookupCoin [#unBData p] [#unBData {N}] [#unValueData {hd('v','val')}]]]"
    X=f"(case [#equalsData a m] false {wrap.replace('@',T)})" if pick=="false" else f"[#equalsData a {wrap.replace('@',f'(case {T} p m)')}]"
    U="[#unListData "+(f"(case [#tailList t] {E0})" if guard=="outs" else "(case t (\\ _ #headList))")+"]"
    miss={"omega":"(case r [s s])","last":"[(case r s) s]","list":"[s s]"}[selfs]; hit="(\\ _ unit)" if selfs=="list" else "unit"
    B=f"(case {X} {miss} {hit})"; dat=lambda b:f"(case [#tailList i] [o [o [o (\\ m f _ _ _ {b})]]])"
    if chain=="in": B=dat(B)
    L={"omega":f"[(\\ s (case {U} [s s])) (\\ s [o (\\ a v r {B})])]","last":f"[(\\ s [(case {U} s) s]) [o (\\ a v r s {B})]]","list":f"[(\\ s [s s {U}]) (\\ s l (case l [o (\\ a v {B})]))]"}[selfs]
    if chain=="out": L=dat(L)
    n="-".join((chain,fields,guard,pick,selfs)); s=f"[(\\ o [o [o (\\ _ t i {L})]]) {O}]"; (H/"combos"/f"{n}.src").write_text(s+"\n")
    h=H/"combos"/f"{n}.hex"; h.write_text(tohex.tohex(s)+"\n"); v,p,q=px.price(h); out.append((v or 9e9,p.bits,q["steps"] if q else 0,n))
out.sort()
for x in out: print("%.3f %d %.1f %s"%x)
