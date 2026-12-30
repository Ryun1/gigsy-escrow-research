"""Refund-only code is free to run, so shrink it by bits alone; also try reusing the lock's own fields, and where `funded` is bound."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
import open1
H="#headList"
REF={"base":"[#lessThanEqualsInteger [#unIData (case [#unConstrData [cr range]] (\\ _ #headList))] [#unIData [#headList dl]]]",
"kfun":"[u (\\ x _ [#lessThanEqualsInteger [#unIData x] [#unIData [#headList dl]]]) [cr range]]",
"dcase":"[#lessThanEqualsInteger [#unIData [u (\\ x _ x) [cr range]]] (case dl (\\ d _ [#unIData d]))]",
"dl3":"(case dl (\\ d _ [#lessThanEqualsInteger [#unIData [u (\\ x _ x) [cr range]]] [#unIData d]]))",
"uni":"(let (i (\\ l [#unIData [#headList l]])) [#lessThanEqualsInteger (case [#unConstrData [cr range]] (\\ _ i)) [i dl]])",
"on":"[(\\ i [#lessThanEqualsInteger (case [#unConstrData [cr range]] (\\ _ i)) [i dl]]) (\\ l [#unIData [#headList l]])]",
"flip":"[u (\\ x _ [(\\ y [#lessThanEqualsInteger [#unIData x] y]) [#unIData [#headList dl]]]) [cr range]]"}
OPT=dict(lv=("r","ada"),x=tuple(REF),mark=("creator","S"),bind=("M","kk","own","preG"),marg=(0,1),lpos=(0,1,2))
def build(o):
    LV=f"(\\ r [#lookupCoin $ $ [#unValueData [{H} r]]])" if o['lv']=="r" else "[#lookupCoin $ $]"
    rd="[lov r]" if o['lv']=="r" else f"[lov [#unValueData [{H} r]]]"
    OUT="[find u own false ins]"
    F0=f"[#lessThanEqualsInteger [u (\\ _ lov) {OUT}]]" if o['lv']=="r" else f"[#lessThanEqualsInteger [lov [#unValueData [u (\\ _ {H}) {OUT}]]]]"
    find=(f"(\\ K v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [K (\\ a b (case [#equalsData a v] (case b (case c (\\ p _ t [(\\ z (case [#equalsData [cr p] [cr z]] z)) (case t [s s])]) [s s])) (\\ _ (case c [{H} b] v))))])])")
    cr=f"[u (\\ a _ (case [#unConstrData a] (\\ tag (case tag {H} #listData))))]"
    m="S" if o['mark']=="S" else "creator"
    kk=f"(\\ j [u (\\ q r [j (case [funded {rd}] {m} q)])])"
    if o['bind']=="kk": kk=f"[(\\ funded j [u (\\ q r [j (case [funded {rd}] {m} q)])]) {F0}]"
    S0="(case sg [find (\\ x x) creator true])"; S="S" if o['mark']=="S" else S0
    # marg: the comparison takes the search result first
    A=f"[cr (case (case tag [#tailList txr] {REF[o['x']]}) (case fields [find {kk}] range))]"
    M=f"(case [#equalsData {S} {A}] unit)" if o['marg'] else f"(case [#equalsData {A} {S}] unit)"
    if o['mark']=="S": M=f"(let (S {S0}) {M})"
    if o['bind']=="M": M=f"(let (funded {F0}) {M})"
    M=f"(case [#dropList 6 txr] (\\ range sg {M}))"; M=f"(case [#unConstrData red] (\\ tag fields {M}))"
    if o['bind']=="own": P=f"(case more [u (\\ own [(\\ funded dt (case dt [u [u (\\ creator dl _ _ _ {M})]])) {F0}])])"
    elif o['bind']=="preG": P=f"(case more [u (\\ own dt [(case dt [u [u (\\ creator dl _ _ funded _ {M})]]) {F0}])])"
    else: P=f"(case more [u (\\ own dt (case dt [u [u (\\ creator dl _ _ _ {M})]]))])"
    b=f"[u [u (\\ ins txr ctxr (case ctxr (\\ red more {P})))]]"
    L=lambda i,b:f"(let (lov {LV}) {b})" if o['lpos']==i else b
    b=L(0,b); b=f"(let (find {find}) {b})"; b=L(1,b); b=f"(let (cr {cr}) {b})"; b=L(2,b)
    return f"(let (u (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) {b})"
open1.OPT=OPT; open1.build=build
if __name__=="__main__": open1.main('candidates/ram-open/open3-best.src')
