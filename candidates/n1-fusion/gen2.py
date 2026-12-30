from gen import *
Kr=K.replace("datum","red")
selK=lambda k,fb:"(case fields (case "+OUT+" [find "+k+"]) "+fb+")"
# b4: H (find returns the whole element) with the red marker (red strictly contains the winner, so never equals it)
mk("UNSAFE-b4-h-red.src",new,fin(opT(R("x")),c3(selK(Kr,ERR))))
mk("UNSAFE-b5-h-red-hole.src",new,fin(opT(R("x")),c3(selK(Kr,"range"))))
# b6: H in the record's own shape (no fusion): refund falls back to range
LE="[#lessThanEqualsInteger [#unIData "+c3("range")+"] "+D+"]"
Hk=H.replace("(\\ k raw _ v c [","(\\ k v c raw _ [")
ownk="(case ins [find f0 [f0 purpose] false])"; sigk="(case signers [find (\\ x x) [f0 datum] true])"
newk=dict(new,OWNV="[f1 [f1 "+ownk+"]]")
oldk=dict(old,OWNV="[f1 "+ownk+"]")
SAFE=lambda k:"(case (case tag "+OUT+" unit) (case fields [find "+k+"] range))"
mk("UNSAFE-b6-record-h.src",newk,"(case [#equalsData "+c3("(case (case tag "+OUT+" "+LE+") (case fields [find "+Kr+"] range))")+" "+sigk+"] unit)",head=Hk)
mk("c1-lead-safe.src",oldk,fin(opT(R("[f0 x]")),c2(SAFE(K)),sigk),head=Hk)
mk("UNSAFE-c2-h-lead-safe.src",newk,fin(opT(R("x")),c3(SAFE(Kr)),sigk),head=Hk)
# d: hole closed by type: equalsByteString on unBData (needs x to be an I on refunds: depth 3; or a constr: depth 2)
EB="(\\ x y [#equalsByteString [#unBData x] [#unBData y]])"
mk("UNSAFE-d1-h-bytes.src",new,fin("(case tag "+EB+" "+R("x")+")",c3(selK(Kr,"range"))))
mk("d2-bytes.src",old,fin("(case tag "+EB+" "+R("[f0 x]")+")",c2(sel("range"))))
# e1: each operator takes the unfinished signer search; the refund finishes it with c = fields, which must be nil
SG="[(case signers [find (\\ x x)]) [f0 datum]]"
A="(\\ s [#equalsData "+c2("(case fields (case "+OUT+" [find "+K+"]))")+" [s true]])"
B="(\\ s [(\\ _ [#lessThanEqualsInteger [#unIData "+c3("range")+"] "+D+"]) [s fields]])"
mk("e1-signer-arg.src",old,"(case [(case tag "+A+" "+B+") "+SG+"] unit)")
# f1: operator picked by the fields, data by the tag
mk("UNSAFE-f1-op-by-fields.src",old,fin("(case fields (\\ _ _ #equalsData) "+R("[f0 x]")+")",c2("(case tag (case fields (case "+OUT+" [find "+K+"])) range)")))
# x: exact credential
W=lambda s:"[#constrData zero [#mkCons "+s+" nil]]"
Hz=H.replace("(\\ _ ins (case","(\\ zero ins (case")
mk("UNSAFE-x1-exact-h.src",new,fin(opT(R("[f0 x]")),c2(selK(Kr,ERR)),W(SIG)),head=Hz)
mk("x2-exact.src",old,fin(opT(R("[f0 [f0 x]]")),"[f0 "+selK(Kr,ERR)+"]",W(SIG)),head=Hz)
