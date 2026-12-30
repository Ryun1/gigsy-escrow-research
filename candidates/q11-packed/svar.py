"""Variants of the caller-supplied-loop design (S-start)."""
import itertools, gen, sys
from gen import *
def spec(hd,lovf,ref,mark,tail,inl):
    h="hd" if hd else "#headList"
    L=(lambda e:f"[ada {e}]") if lovf else lov
    top={}
    if hd: top["hd"]="#headList"
    top["f0"]=f"(\\ x (case [#unConstrData x] (\\ _ {h})))"; top["f1"]=f"(\\ x [{h} (case [#unConstrData x] (\\ _ #tailList))])"
    top["ada"]="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if lovf else ADA
    top["start"]="(\\ g raw _ (case [#unListData raw] [g g]))"
    R="ref" if ref else "[f0 purpose]"
    sI=f"(\\ s h t (case [#equalsData [f0 h] {R}] [(\\ z (case [#equalsData {cr('h')} [f0 [f0 z]]] z)) {REC}] [f1 h]))"
    X=f"(case ins (\\ raw _ (case [#unListData raw] [(\\ g [g g]) {sI}])))" if inl else f"(case ins [start {sI}])"
    hit="(case e error v)"
    sP=f"(\\ s o t (case [#equalsData (case [funded {L('o')}] {mark} [f0 o]) v] (case t [s s]) {hit}))"
    W=f"(case (case tag {OUTS} {EARLY('datum')}) (case fields (\\ v e [start {sP}]) purpose))"
    inner=("ref [f0 purpose] " if ref else "")+f"datum [f0 [f1 purpose]] funded [{LE} {L(X)}]"
    if tail:   # the signer search itself does the self-award test and returns unit
        fin=f"(case signers [start (\\ s h t (case [#equalsData h [f0 datum]] (case t [s s]) (case [#equalsData [f0 [f0 {W}]] h] unit)))])"
    else:
        fin=f"[#equalsData [f0 [f0 {W}]] (case signers [start (\\ s h t (case [#equalsData h [f0 datum]] (case t [s s]) h))])]"
    return top,inner,fin,tail
_t=gen.text
best=[]
for o in itertools.product((0,1),(0,1),(0,1),("datum","red"),(0,1),(0,1)):
    top,inner,fin,tail=spec(*o)
    gen.F0,gen.F1,gen.ADA=top["f0"],top["f1"],top["ada"]
    gen.text=(lambda d,p,i,f:_t(d,p,i,f).replace(f"(case {f} unit)",f)) if tail else _t
    sp=({k:v for k,v in top.items() if k in("hd","start")},inner,fin)
    r=ev("x",sp)
    if r: best.append((r,o))
best.sort(key=lambda x:x[0][0])
for r,o in best[:6]: print(f"award {r[0]:.0f} bits {r[1]} run {r[2]:.0f} diffs {r[3]}",o)
open("candidates/q11-packed/S-best.src","w").write(best[0][0][4]+"\n")
