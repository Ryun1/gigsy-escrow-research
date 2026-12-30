"""Variants of base-11124 for Q48."""
from build2 import sub,H
b=(H.parent/"x0/base-11124.src").read_text().strip(); D="[#unIData [#headList dl]]"
R=r"(case [#lessThanEqualsInteger [#unIData (case [#unConstrData bnd] (\ _ #headList))] "+D+"] fields)"
A=r"(case tag (case fields (\ w extra "; E="] rest))) "+R+")"
V={}
# dispatch on the fields; both sides prove the tag
V["z1-fielddispatch"]=sub(b,(A,r"(case fields (\ w extra "),(E,"] (case tag rest))) "+R.replace("] fields)","] tag)")+")"))
# UNSAFE: as z1 without the award's tag proof: Constr 1 [w, hash] or Constr 2 [w, datum] pays a key with a datum
V["UNSAFE-z2-notag"]=sub(b,(A,r"(case fields (\ w extra "),(E,"] rest)) "+R.replace("] fields)","] tag)")+")"))
# refund's step written as an opening
V["z3-open"]=sub(b,(R,r"[open (\ s _ (case [#lessThanEqualsInteger [#unIData s] "+D+"] fields)) bnd]"))
# first as a helper again
V["z4-first"]=sub(b,("(let (open","(let (open",),(" search (\\",r" first [open (\ a _ a)] search (\ "[:-1]),(r"(case [#unConstrData w] (\ _ #headList))","[first w]"),(r"(case [#unConstrData bnd] (\ _ #headList))","[first bnd]"))
# UNSAFE (negative deadlines can't be refunded; start = deadline passes if the datum has a third field)
V["UNSAFE-z5-serialise"]=sub(b,(R,"(case [#lessThanEqualsByteString [#serialiseData bnd] [#serialiseData [#constrData tag dl]]] fields)"))
if __name__=="__main__":
    for k,v in V.items(): (H/f"{k}.src").write_text(v+"\n")
