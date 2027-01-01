"""f2.py  checks put back by hand into the frames of f1.py, and more frames"""
from lib import *
D={}
fc=lambda x,**k: prog(f"[(case fs (\\ w ex [#equalsData {KEY(**k)}]) [#lessThanEqualsInteger {ST}]) {x}]",end="unit")
one=lambda m,x="cre": f"(case [#tailList [#unMapData {m}]] error {x})"
# --- one redeemer back into alone-a (1,422 bits, room 41 & 19.5 run, 33 & 63)
D["alone-r1"]=named(fc(f"[(\\ m (case tag {one('m')} {DL})) {SIG}]"))
# the empty tail and a false share one case: cons applied to a number fails by itself
D["alone-r2"]=fc(f"[(\\ m (case (case tag [#tailList [#unMapData m]] false) {DL} cre)) {SIG}]")
# the refund's own false comes from its empty field list
D["UNSAFE-alone-r3"]=prog(f"[(case fs (\\ w ex m (case [#equalsData cre {KEY()}] [#tailList [#unMapData m]])) (\\ _ (case tag error [#lessThanInteger {DL} {ST}]))) {SIG}]")
# compared with the poster's key when there's a second redeemer: true is the wrong answer
D["alone-r4"]=prog(f"[(case fs (\\ w ex c [#equalsData cre [c {KEY()} cre]]) [#lessThanEqualsInteger {ST}]) [(case tag (\\ m (case [#unMapData m] (\\ _ #chooseList))) (\\ _ {DL})) {SIG}]]",end="unit")
# --- tag back into tag-a (1,448 bits, room 7 & 49, 15 & 5)
D["tag-r1"]=prog(f"[(case fs {AW()} (\\ _ (case tag error [#lessThanInteger {DL} {ST}]))) [#unMapData {SIG}]]").replace("[#constrData kt ex]","[#constrData (case tag kt) ex]")
D["UNSAFE-tag-r2"]=prog(f"[(case fs {AW(b='tag')} (\\ _ (case [#lessThanEqualsInteger {ST} {DL}] tag))) [#unMapData {SIG}]]")
D["tag-r3"]=prog(f"[(case fs {AW(end='(case tag #tailList)')} (\\ _ (case tag error [#lessThanInteger {DL} {ST}]))) [#unMapData {SIG}]]")
D["tag-r4"]=prog(f"[(case tag (\\ m [(case fs {AW()}) [#unMapData m]]) (\\ _ (case fs error [#lessThanInteger {DL} {ST}]))) {SIG}]")
# deadline fetched by the tag from the datum's own field list (tag 0 gives the poster's key, no number; 2 and up nothing)
F1=prog(f"[(case fs {AW(b='tag')} (\\ _ [#lessThanInteger [#unIData [#headList [#dropList tag F]]] {ST}])) [#unMapData {SIG.replace('cre','[#headList F]')}]]")
F1=F1.replace("[O [O (\\ cre dl nil _ (case","[O (\\ dat nil _ (case [#unConstrData dat] (\\ _ F (case").replace("[#equalsData cre ","[#equalsData [#headList F] ").replace("unit))]]))]]))]","unit))]]))))]))]")
D["UNSAFE-tag-r5"]=F1
# --- signature back into sign-bN (1,427 bits, room 36 & 237, 28 & 281)
D["sign-r1"]=named(fc(f"(case tag {one(SIG)} [(\\ _ {DL}) {SIG}])"))
D["sign-r2"]=named(fc(f"(case g (\\ sg rest [(\\ h (case tag {one('[h rest]')} [#unIData [h dl]])) [W [#equalsData cre] sg]]))"))
D["sign-r3"]=named(fc(f"(case g [W [#equalsData cre]])").replace(SIG+"]",f"(case g (\\ sg rest [#unIData_ [W [#equalsData cre] sg (case tag rest dl)]]))]") ) if 0 else named(prog(f"[(case fs (\\ w ex m (case [#equalsData cre {KEY()}] [#tailList [#unMapData m]])) (\\ d [#lessThanInteger [#unIData d] {ST}])) (case g (\\ sg rest [W [#equalsData cre] sg (case tag rest dl)]))]"))
# --- deadline back into dl-b (1,366 bits, room 97 & 70, 89 & 114) and dl-a (1,363)
D["dl-r1"]=prog(f"[(case tag (\\ m [(case fs {AW()}) [#unMapData m]]) (\\ _ (case [#lessThanEqualsInteger {ST} {DL}] fs))) {SIG}]")
D["dl-r2"]=prog(f"[(case fs {AW(b='tag')} (\\ l (case [#lessThanEqualsInteger {ST} {DL}] l))) [(case tag #unMapData (\\ _ fs)) {SIG}]]")
D["dl-r3"]=prog(f"[(case fs {AW()} [O (\\ s _ [#lessThanInteger {DL} [#unIData s]])]) [(case tag #unMapData (\\ _ bnd)) {SIG}]]")
D["dl-r4"]=prog(f"[(case fs {AW()} (\\ l (case [#lessThanEqualsInteger {ST} [#unIData l]] unit))) [(case tag #unMapData (\\ _ [#headList dl])) {SIG}]]",end="error unit").replace("] unit)))","] true)))")
# --- poster back into poster-a (1,434 bits, room 29 & 51, 21 & 95)
k2=f"(case [#unConstrData {first('w')}] (\\ kt kl (case [#equalsData cre [#headList kl]] [(\\ _ #tailList) {pay()}])))"
D["poster-r1"]=prog(f"[(case fs (\\ w ex {k2}) [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
D["poster-r2"]=prog(f"[(case fs (\\ w ex {k2.replace('[#headList kl]','[P kl]').replace('[(\\ _ #tailList) '+pay()+']','#tailList')}) [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]").replace("[P kl]",f"[{pay()} kl]")
D["poster-r3"]=prog(f"[(case fs (\\ w ex (case (case [#equalsData cre {KEY()}] tag) #tailList)) [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
# --- no wallet, no extra: frames of their own
D["UNSAFE-wallet-a"]=prog(f"[(case fs (\\ w ex [O [O (\\ key _ _ (case [#equalsData cre key] [(\\ _ #tailList) {pay('tag','tag')}]))] w]) [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
D["UNSAFE-wallet-b"]=prog(f"[(case fs {AW(a='tag',b='tag',pat=chr(92)+' _')} [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
D["UNSAFE-extra-a"]=prog(f"[(case fs {AW(ex='nil').replace('w ex','w _')} [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
D["UNSAFE-extra-b"]=prog(f"[(case tag (\\ m [(\\ w (case [#equalsData cre {KEY(b='tag',ex='nil')}] #tailList)) [#headList fs] [#unMapData m]]) (\\ _ (case fs error [#lessThanInteger {DL} {ST}]))) {SIG}]")
for n,s in D.items(): assert s.count("(")==s.count(")") and s.count("[")==s.count("]"),n
if __name__=="__main__": show(D)
