"""Bigger changes outside `find`: shared opener T, fused award/refund comparison, creator-from-search, tail binding, u variants."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
import open1
H="#headList"
OPT=dict(lv=("r","ada"),u=("fs","T","snd"),W=("std","fused_err","fused_rng"),outs=("tail","skip"),S=("in","let"),late=("cr","u","k"),crT=(0,1),bindrange=(0,1),ctx=("uu","list"),lpos=(0,1,2))
def build(o):
    T=o['u']=="T"
    if o['crT'] and not T: return None
    opn=lambda F,x:f"[op {F} {x}]" if T else f"(case [#unConstrData {x}] {F})"
    LV=f"(\\ r [#lookupCoin $ $ [#unValueData [{H} r]]])" if o['lv']=="r" else "[#lookupCoin $ $]"
    rd=(lambda x:f"[lov {x}]") if o['lv']=="r" else (lambda x:f"[lov [#unValueData [{H} {x}]]]")
    OUT="[find u own false ins]"
    F0=f"[#lessThanEqualsInteger [u (\\ _ lov) {OUT}]]" if o['lv']=="r" else f"[#lessThanEqualsInteger [lov [#unValueData [u (\\ _ {H}) {OUT}]]]]"
    find=(f"(\\ K v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [K (\\ a b (case [#equalsData a v] (case b (case c (\\ p _ t [(\\ z (case [#equalsData [cr p] [cr z]] z)) (case t [s s])]) [s s])) (\\ _ (case c [{H} b] v))))])])")
    g=f"(\\ tag (case tag {H} #listData))"
    cr=f"[u (\\ a _ {opn(g,'a')})]"
    ref=lambda x:{"cr":opn(f"(\\ _ {H})",x),"u":f"[u (\\ x _ x) {x}]","k":None}[o['late']]
    def X(e):
        if o['late']=="k": return f"[u (\\ x _ [#lessThanEqualsInteger [#unIData x] [#unIData [{H} dl]]]) {e}]"
        return f"[#lessThanEqualsInteger [#unIData {ref(e)}] [#unIData [{H} dl]]]"
    kk=f"(\\ j [u (\\ q r [j (case [funded {rd('r')}] creator q)])])"
    outs="[#tailList txr]" if o['outs']=="tail" else "outs"
    S0="(case sg [find (\\ x x) creator true])"; S="S" if o['S']=="let" else S0
    if o['W']=="std": M=f"(case [#equalsData [cr (case (case tag {outs} {X('[cr range]')}) (case fields [find {kk}] range))] {S}] unit)"
    else:
        fb="range" if o['W']=="fused_rng" else "(case tag error range)"
        M=f"(case [(case tag #equalsData (\\ x _ {X('x')})) [cr (case fields (case {outs} [find {kk}]) {fb})] {S}] unit)"
    if o['S']=="let": M=f"(let (S {S0}) {M})"
    M=f"(let (funded {F0}) {M})"
    n=6 if o['outs']=="tail" else 5
    M=f"(case [#dropList {n} {'txr' if n==6 else 'outs'}] (\\ range sg {M}))"
    if n==5: M=f"(case txr (\\ _ outs {M}))"
    M=opn(f"(\\ tag fields {M})","red")
    M=f"(case more [u (\\ own dt (case dt [u [u (\\ creator dl _ _ _ {M})]]))])"
    if o['ctx']=="uu": b=f"[u [u (\\ ins txr ctxr (case ctxr (\\ red more {M})))]]"
    else: b=f"[u (\\ tx ctxr (case ctxr (\\ red more [u (\\ ins txr {M}) tx])))]"
    if o['bindrange']: return None
    L=lambda i,b:f"(let (lov {LV}) {b})" if o['lpos']==i else b
    b=L(0,b); b=f"(let (find {find}) {b})"; b=L(1,b); b=f"(let (cr {cr}) {b})"; b=L(2,b)
    un={"fs":"(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))","T":"(\\ k [op (\\ _ fs (case fs k))])","snd":"(\\ k x (case [#sndPair [#unConstrData x]] k))"}[o['u']]
    b=f"(let (u {un}) {b})"
    if T: b=f"(let (op (\\ k x (case [#unConstrData x] k))) {b})"
    return b
open1.OPT=OPT; open1.build=build
if __name__=="__main__": open1.main('candidates/ram-open/open2-best.src')
