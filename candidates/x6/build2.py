"""Variants of base-11153 for Q48."""
from pathlib import Path
H=Path(__file__).resolve().parent; b=(H.parent/"x0/base-11153.src").read_text().strip()
def sub(s,*prs):
    for a,c in prs: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,c)
    return s
S="[#unIData [first [first [first range]]]]"; D="[#unIData [#headList dl]]"; F=r"first [open (\ a _ a)] "
LTE=f"(case [#lessThanEqualsInteger {S} {D}] fields)"
A0=r"(case tag (case fields (\ w extra "; W="[#unConstrData [first w]]"
V={}
# award only: what the program would cost if a refund were free
V["UNSAFE-w0-awardonly"]=sub(b,(LTE,""),(r"(case [#dropList 6 txr] (\ range g (case [#unMapData (case g [search [#equalsData poster]])]",r"(case [#unMapData (case [#dropList 7 txr] [search [#equalsData poster]])]"),(r"(\ _ rest (case (case",r"(\ _ rest (case (case"),(" error unit))))))]]",r" error unit))))]]"),(F,""),("[first w]",r"[open (\ c _ c) w]"),(r"\ poster dl _ _",r"\ poster _ _ _"))
# choose by the fields; each side then proves its own tag: (case tag extra) and (case .. tag)
V["w1-fielddispatch"]=sub(b,(A0,r"(case fields (\ w extra "),("(case rest error extra)))) "+LTE+")",f"(case rest error (case tag extra)))) (case [#lessThanEqualsInteger {S} {D}] tag))"))
# no first helper
V["w2-opens"]=sub(b,(F,""),(LTE,r"[open [open [open (\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] "+D+r"] fields))]] range]"),(W,r"[#unConstrData [open (\ c _ c) w]]"))
# lower bound opened on the way to the signers (always possible), two firsts left
V["w3-lowerfirst"]=sub(b,(r"(\ range g (case",r"[open (\ range _ g (case"),(" error unit))))))]]"," error unit)))))])]]"),(S,"[#unIData [first [first range]]]"))
# the refund as a search that hits at once: test 'deadline < start', the hit takes the head of [None-like list]; needs fields empty
V["w4-searchhit"]=sub(b,(LTE,r"(case [search (\ _ [#lessThanInteger "+D+" "+S+"]) ins cr] error)")) if 0 else None
# CBOR order on Constr 1 [time]
V["UNSAFE-w5-serialise"]=sub(b,(LTE,"(case [#lessThanByteString [#serialiseData [first [first range]]] [#serialiseData [#constrData tag dl]]] fields)"))
V={k:v for k,v in V.items() if v}
if __name__=="__main__":
    for k,v in V.items(): (H/f"{k}.src").write_text(v+"\n")
