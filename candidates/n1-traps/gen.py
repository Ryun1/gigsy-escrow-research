"""Writes the trap variants next to this file. Every one is an edit of the 217 record."""
from pathlib import Path
H=Path(__file__).parent; R=(H/'../gigsy-217.src').read_text(); E=(H/'../r2-ledger/exact-red.src').read_text()
def sub(s,*prs):
    for a,b in prs:
        assert s.count(a)>=1,(a,s); s=s.replace(a,b)
    return s
W=lambda n,s:(H/n).write_text(s)
F0="f0 (\\ x (case [#unConstrData x] (\\ _ #headList))) "; F1="f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))]) "
ADA=" ada [#lookupCoin $ $]"
OWN="(case ins [find f0 [f0 purpose] false])"
RED=("]]]] datum [f0 o]","]]]] red [f0 o]")
# t1: find always returns the element itself; the marker must then be `red` (acyclic: red contains the winner)
rh=[RED,("(case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z)","(case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 [f1 z]]]] z)"),
    ("[f1 "+OWN+"]","[f1 [f1 "+OWN+"]]"),
    ("     [f0 [f0 (case (case tag","     [f0 [f0 [f0 (case (case tag"),(" purpose))]]\n"," range))]]]\n")]
W('t1-callable.src',sub(R,("(case c [f1 h] v)","(case c h h)"),*rh))
W('t1b-errwrap.src',sub(R,("(case c [f1 h] v)","h"),*rh,("(case fields [find (\\ o","(case fields (\\ win rest (case rest error [find (\\ o"),("red [f0 o]))] range","red [f0 o])) win true])) range")))
# t2: lovelace reader as one function, of the value or of the output
def lov(s,body,use):
    return sub(s,(ADA,""),("[ada [#unValueData [f1 "+OWN+"]]]",use(OWN)),("[ada [#unValueData [f1 o]]]",use("o")),
        ("find (\\ k v c raw","lov (\\ o [#lookupCoin $ $ [#unValueData "+body+"]]) find (\\ k v c raw"))
for n,s in (('t2',R),('t2x',E)):
    W(n+'-lovvalue.src',lov(s,"o",lambda x:"[lov [f1 "+x+"]]")); W(n+'-lovout.src',lov(s,"[f1 o]",lambda x:"[lov "+x+"]"))
# t3x: script credential drops its only field, so the hash is never compared
W('t3x-drop.src',sub(R,("  (case [#equalsData\n     [f0 [f0 (case (case tag","  (case [#equalsData\n     [(\\ q (case (case [#unConstrData q] #dropList) (\\ h _ h) red)) [f0 (case (case tag")))
# x*-pad: order of ada, only the padding moves
for i,(a,b) in enumerate([(F0,"ada [#lookupCoin $ $] "+F0),(F1,"ada [#lookupCoin $ $] "+F1),("find (\\ k","ada [#lookupCoin $ $] find (\\ k")]):
    W(f'x{i}-pad.src',sub(sub(E,(ADA,"")),(a,b)))
# t4: one dispatch on the redeemer's fields; a wrong tag traps by reading the wrong transaction field
SEL="(case (case tag (case ins (\\ _ #tailList)) EARLY)"
EARLY="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
a=R.index("(case (case tag"); b=R.index("purpose))]]\n")+len("purpose))")
F="(\\ o (case [funded [ada [#unValueData [f1 o]]]] red [f0 o]))"
W('t4-fields.src',R[:a]+f"(case fields (\\ win rest (case [#dropList tag (case ins (\\ _ #tailList))] [find {F} win rest])) (case tag error (case {EARLY} purpose)))"+R[b:])
# t5: self-award moves into the payout key: a payment to the poster gets the marker, so naming the poster finds nothing and nil traps
W('t5-marker.src',R[:a]+f"(case (case tag (case ins (\\ _ #tailList)) {EARLY}) (case fields [find (\\ o (case [funded [ada [#unValueData [f1 o]]]] red (case [#equalsData [f0 [f0 [f0 o]]] [f0 datum]] [f0 o] red)))] purpose))"+R[b+2:])
# t5, repaired: the winner is an address or the purpose, the poster's key is bytes, so the last comparison is only there to give unit
W('t5-marker.src',sub((H/'t5-marker.src').read_text(),("[f0 [f0 (case (case tag","(case (case tag")))
# t6: flagless find; the first input under the lock's credential must BE the lock, else `error` (linear form of r2-internals/quad.src)
Q=(H/'../r2-internals/quad.src').read_text()
QO="(case ins [find (\\ h [f0 (case ins [find cred [cred h]])]) [f0 purpose]])"
T6=sub(Q,(QO,"[(\\ own (case [#equalsData own (case ins [find cred [cred own]])] error own)) (case ins [find f0 [f0 purpose]])]"))
W('t6-first.src',T6)
LV=lambda s:sub(s,(" ada [#lookupCoin $ $]",""),("find (\\ k v raw","lov (\\ o [#lookupCoin $ $ [#unValueData [f1 o]]]) find (\\ k v raw"),("[ada [#unValueData [f1 o]]]","[lov o]"))
W('t6l-first.src',LV(sub(T6,("[ada [#unValueData [f1 [f1 [(","[lov [f1 [("),("[f0 purpose]])]]]]]]","[f0 purpose]])]]]]"))))
W('t7-quadlov.src',LV(sub(Q,("[ada [#unValueData [f1 [f1 "+QO+"]]]]","[lov [f1 "+QO+"]]"))))
