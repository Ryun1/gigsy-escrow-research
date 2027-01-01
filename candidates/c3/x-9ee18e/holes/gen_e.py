"""escrow and two-of-three drafts with one fact missing"""
import sys; sys.path.insert(0,"../proofs")
from build import prog,W,O,SIG,V
from build2 import DL,T5,R5
H="(\\ _ #headList)"
body=lambda a,r=R5,t0="#unMapData",t1=T5,sig=SIG: prog(f"[(case fs {a} {r}) [(case tag {t0} {t1}) {sig}]]")
def A(v=V,eq=True):
    key=f"(case [#unConstrData (case [#unConstrData w] {H})] (\\ kt [W [#equalsData [#constrData kt [#mkCons w [#mkCons {v} [#mkCons [#constrData kt ex] closed]]]]] (case tx {H})]))"
    return f"(\\ w ex (case [#equalsData cre {key}] #tailList))" if eq else f"(\\ w ex [(\\ _ #tailList) {key}])"
V0="(case [#unListData ins] [O (\\ _ res _ [O (\\ _ #headList) [#headList res]])])"
D={"UNSAFE-e-signed":body(A(),sig=f"(case g {H})"),"UNSAFE-e-notposter":body(A(eq=False)),"UNSAFE-e-own":body(A(V0)),
"UNSAFE-e-own-signed":body(A(V0),sig=f"(case g {H})"),
"UNSAFE-e-deadline":body(A(),r="(\\ _ true)",t1="(\\ _ unit)"),
"UNSAFE-e-later":body(A(),r="(\\ _ true)")}
import gen_t as g
E="(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r %s)))"; SG=g.SIG
B0="(\\ p h t y (case [#equalsData y h] [(case t [p p]) y] (\\ m m)))"
D["UNSAFE-t-nostr-once"]=E%f"[(\\ S [(\\ _ unit) (case (case {SG} S) S)]) (case {g.KEYS} [(\\ p [p p]) {B0}])]"
D["UNSAFE-t-nostr-byte"]=E%f"[(\\ S [(\\ _ unit) (case (case {SG} S) S)]) (case {g.KEYS} [(\\ p [p p]) {B0.replace('[#equalsData y h]','[#equalsByteString [#unBData y] [#unBData h]]')}])]"
for n,b in D.items(): open(f"d/{n}.src","w").write(b.strip()+"\n")
