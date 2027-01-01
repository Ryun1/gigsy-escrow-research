"""sk.py: the layouts gen.py can't express, written out; prices them and writes NAME.src and .hex"""
import sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent)); from gen import *
O_="(\\ k x (case (case [#unConstrData x] #dropList) k))"; O4="(\\ k x [(case (case [#unConstrData x] #dropList) k) k])"
M="[#unMapData [#headList [#dropList 8 t]]]"; U="[#unListData (case t (\\ _ #headList))]"; INFO="(case i (\\ _ #headList))"
V="[#unValueData [#headList v]]"; T="[#lessThanEqualsInteger [#unIData [#headList h]] [#lookupCoin [#unBData p] [#unBData n] "+V+"]]"
WK="(case f (\\ p g (case g (\\ n h @))))"
top=lambda b,o=O_:f"[(\\ o [o [o (\\ _ t i (case [#tailList {M}] error {b}))]]) {o}]"
dat=lambda b:f"[o [o [o (\\ m f {b})]] {INFO}]"
S={}
# the look-up built up as the fields arrive, handed on as a function of the value
S["look"]=top(dat("(case f (\\ p [(\\ q g (case g (\\ n [(\\ q h [(\\ s (case "+U+" [s s])) (\\ s [o (\\ a v r (case (case [#equalsData a m] false [#lessThanEqualsInteger [#unIData [#headList h]] [q "+V+"]]) (case r [s s]) (\\ _ _ unit)))])]) [q [#unBData n]]]))) [#lookupCoin [#unBData p]]]))"))
# a walker that takes each field and feeds it to the look-up
S["walk"]=top(dat("[(\\ w (case f [w (\\ q g (case g [w (\\ q h [(\\ s (case "+U+" [s s])) (\\ s [o (\\ a v r (case (case [#equalsData a m] false [#lessThanEqualsInteger [#unIData [#headList h]] [q "+V+"]]) (case r [s s]) (\\ _ _ unit)))])]) q])) #lookupCoin])) (\\ k q x [k [q [#unBData x]]])]"))
# finding by address gives value and rest; too small: found again from there
S["again"]=top(dat(WK.replace("@","[(\\ y (case "+U+" [y y])) (\\ y [(\\ s [s s]) (\\ s [o (\\ a v r (case [#equalsData a m] (case r [s s]) (case "+T+" (case r [y y]) (\\ _ _ unit))))])])]")))
# both tests with the miss written twice
S["twice"]=top(dat(WK.replace("@","[(\\ s (case "+U+" [s s])) (\\ s [o (\\ a v r (case [#equalsData a m] (case r [s s]) (case "+T+" (case r [s s]) (\\ _ _ unit))))])]")))
# the search takes the record, its opener inside (counter): outputs and the way in both use it
S["inside"]=top(dat(WK.replace("@","[(\\ s (case "+U+" [s s])) (\\ s x r (case (case [#unConstrData x] #dropList) (\\ a v (case (case [#equalsData a m] false "+T+") (case r [s s]) (\\ _ _ unit)))))]")))
# the opener hands its k back, so the loop needs no name
L4="(case "+U+" [o (\\ a v k r (case (case [#equalsData a m] false "+T+") (case r [o k]) HIT))])"
S["back"]=f"[(\\ o [o [o (\\ _ t _ i (case [#tailList {M}] error [o [o [o (\\ m f {WK.replace('@',L4.replace('HIT','(\\ _ _ _ _ _ _ unit)'))})]] {INFO}]))]]) {O4}]"
# the same, and one k opens info, option and datum: more fields left means it's the datum
D1="[o (\\ m f k (case f (\\ p g (case g (\\ n h "+L4+"))) [o k m])) "+INFO+"]"
S["deeper"]=f"[(\\ o [o [o (\\ _ t _ i (case [#tailList {M}] error {D1.replace('HIT','(\\ _ unit)')}))]]) {O4}]"
# enough of the token as a list that's left: dropping (amount - quantity) from the last cell
S["drop"]=top(dat(WK.replace("@","[(\\ s (case "+U+" [s s])) (\\ s [o (\\ a v r (case (case [#equalsData a m] false (case [#dropList [#subtractInteger [#unIData [#headList h]] [#lookupCoin [#unBData p] [#unBData n] "+V+"]] h] (\\ _ _ true) false)) (case r [s s]) (\\ _ _ unit)))])]")))
# from gen.py: which are really different
G=lambda *c:lines(*c)
S["g-hit"]=G("out","hit","two","false","tail","head","first"); S["g-hit-choose"]=G("out","hit","one","false","choose","tail","first")
S["g-in"]=G("in","hit","two","false","tail","head","first"); S["g-in-one"]=G("in","hit","one","false","unit","head","first")
S["g-maker"]=G("maker","hit","two","pick","tail","head","first"); S["g-maker-one"]=G("maker","hit","one","pick","unit","head","last")
S["g-list"]=G("in","hit","one","false","unit","head","list")
for n,s in S.items():
    (W/(n+".src")).write_text(s+"\n"); f=W/(n+".hex"); f.write_text(tohex.tohex(s)+"\n"); p=engine.Program(str(f)); r=engine.score(p,score)
    print(f"{n:13}",f"{r['award']} {p.bits} bits {r['steps']} steps" if r else f"refuses a scored one, {p.bits} bits")
