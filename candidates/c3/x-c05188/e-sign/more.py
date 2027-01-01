from frames import *
T="[#equalsData cre]"; CR=f"(case [#unConstrData w] {N})"; UM="#unMapData"
def old(sig=SIG,A=None,R=f"[#lessThanInteger {DL}]",tag=None,end="error unit",**k):
    A=A or rf"(\ w ex (case [#equalsData cre {KEY(CR)}] #tailList))"; tag=tag or rf"(case tag #unMapData (\ _ {START}))"
    return frame(rf"(case [(case fs {A} {R}) [{tag} {sig}]] {end})",**k)
G={}
# a first look at the head, the shared search on a miss; both end in #headList, which takes the rest
G["head-first"]=old(rf"(case g (\ sg (case [#equalsData cre [#headList [#unListData sg]]] [W {T} sg] #headList)))")
# first look, list opened once, miss through a second loop of its own
G["own-loop"]=old(rf"(case g (\ sg (case [#unListData sg] [(\ p [p p]) (\ s h t (case [#equalsData cre h] (case t [s s]) #headList))])))")
# test named, both uses
def nameT(s):
    a=r"(\ cre dl nil _ "; i=s.index(a)+len(a); d=0
    for j in range(i,len(s)):
        d+=(s[j] in "([")-(s[j] in ")]")
        if d==0: break
    body=s[i:j+1].replace("[#equalsData cre]","eq").replace("[#equalsData cre ","[eq ")
    return s[:i]+rf"[(\ eq {body}) [#equalsData cre]]"+s[j+1:]
G["test-named"]=nameT(F["ctl"]); G["pick-test-named"]=nameT(F["pick"])
# compared as bytes: cre taken out once
s=nameT(F["ctl"]).replace(r"[#equalsData cre]",r"[(\ c h [#equalsByteString c [#unBData h]]) [#unBData cre]]")
G["bytes"]=s
# only the signature on bytes
G["bytes-sign"]=old(r"(case g [W (\ h [#equalsByteString [#unBData cre] [#unBData h]])])")
# the proven #headList gives the map or the deadline
G["proof-is-head"]=frame(rf"(case [(case fs (\ w ex (case [#equalsData cre {KEY(CR)}] #tailList)) (\ d [#lessThanInteger d {START}])) (case g (\ sg r [(case tag #unMapData #unIData) [W {T} sg (case tag r dl)]]))] error unit)")
# the tail straight to #chooseList; the refund's comparison is what's opened
G["pick-open"]=frame(rf"(case [(case tag #unMapData (\ _ [#lessThanEqualsInteger {START} {DL}])) {SIG}] (case fs (\ w ex _ mt (case [#equalsData cre {KEY('[O [#chooseList mt] w]')}] unit)) unit))")
# payment inside the input's test, the input's hit is the key's #headList
VI=rf"[O {N} [#headList res]]"
G["nested"]=frame(rf"(case [(case fs (\ w ex m [#equalsData cre (case [#unConstrData {CR}] (\ kt [W [O (\ r res (case [#equalsData r own] false [(\ _ #tailList) [W [#equalsData {exp(val=VI)}] {OUTS}] m]))] ins]))]) [#lessThanEqualsInteger {START}]) [(case tag #unMapData (\ _ {DL})) {SIG}]] unit)")
# signature per path
G["per-path"]=frame(rf"(case [(case fs (\ w ex (case [#equalsData cre {KEY(CR)}] #tailList)) [#lessThanInteger {DL}]) (case tag [#unMapData {SIG}] [#unIData (case [#unConstrData bnd] (\ _ [W {T} [#headList g]]))])] error unit)")
# one redeemer by a plain test in the false-is-good frame
G["false-plain"]=frame(rf"(case [(case fs (\ w ex m (case [#tailList m] error [#equalsData cre {KEY(CR)}])) [#lessThanEqualsInteger {START}]) [(case tag #unMapData (\ _ {DL})) {SIG}]] unit)")
# tag 0 hands over the picker itself
G["pick-made"]=frame(rf"(case [(case fs (\ w ex m [#equalsData cre {KEY('[O m w]')}]) [#lessThanEqualsInteger {START}]) [(case tag (\ r (case [#unMapData r] (\ _ #chooseList))) (\ _ {DL})) {SIG}]] unit)")
# pick on the key itself, the payment's tags from the redeemer: K is not proved
G["UNSAFE-pick-key"]=frame(rf"(case [(case fs (\ w ex m [#equalsData cre [O {PICK} (case [#unConstrData w] (\ _ [W [#equalsData {exp('tag','tag')}] {OUTS}]))]]) [#lessThanEqualsInteger {START}]) [(case tag #unMapData (\ _ {DL})) {SIG}]] unit)")
# the same without a choice by tag
G["UNSAFE-pick-no-tag"]=frame(rf"(case [(case fs (\ w ex m [#equalsData cre {KEY('[O (case [#unMapData m] (\ _ #chooseList)) w]')}]) (\ _ [#lessThanEqualsInteger {START} {DL}])) {SIG}] unit)")
# signature before the range is opened
G["sign-early"]=frame("X").replace(r"(case [#dropList 6 tx] [O [O (\ bnd closed _ g"+"\n X)]])",rf"(case [#dropList 6 tx] [O [O (\ bnd closed _ g (case [(case fs (\ w ex (case [#equalsData cre {KEY(CR)}] #tailList)) [#lessThanInteger {DL}]) [(case tag #unMapData (\ _ {START})) (case [#dropList 7 tx] [W {T}])]] error unit))]])")
WHY={"UNSAFE-pick-key":"# UNSAFE: the winner's credential tag is never proven, so a script can win\n","UNSAFE-pick-no-tag":"# UNSAFE: the redeemer's tag is never proven for a refund, and only half for an award\n"}
if __name__=="__main__":
    for n,s in G.items(): (H/f"{n}.src").write_text(WHY.get(n,"")+s+"\n")
