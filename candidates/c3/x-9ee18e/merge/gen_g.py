from gen import *
G="g (\\ p [#unConstrData (case p (\\ _ #headList))])"
# output's second field of record X, X = data
VALG="(case [g (case [#unConstrData [W (\\ x (case [#unConstrData x] (\\ _ (\\ y (case y (\\ r res (case [#equalsData r own] false (constr 1 res)))))))) ins]] ) ])"
def value(own): 
    hit=f"[W (\\ x (case (case [#unConstrData x] #dropList) (\\ r res (case [#equalsData r {own}] false (constr 1 res))))) ins]"      # the output, as data
    return f"(case (case [#unConstrData {hit}] #dropList) (\\ _ #headList))"
def pay(k,w,tail,own,h=""): return f"[W [#equalsData [#constrData {k} [#mkCons {w} [#mkCons {value(own)} {tail}]]]] (case tx (\\ _ #headList)){h}]"
SIGN="(case [#dropList 7 tx] [W [#equalsData cre]])"
HEAD="(\\ c (case [#unConstrData c] (\\ _ f (case (case f (\\ _ g)) (\\ _ i (case (case [g [g i]] #dropList) (\\ cre dl (case (case [#unConstrData [#headList f]] #dropList) (\\ ins tx "
put("g1","award: time-lock's 'second as a record' for the way in, the search helper for the three searches",
 HEAD+f"(case [(case [#unMapData {SIGN}] (\\ _ (case [g f] (\\ tag fs (case tag (case fs (\\ w (case [#equalsData cre (case [g [#unConstrData w]] (\\ kt {pay('kt','w',CON,'[#headList i]')}))] #chooseList)))))))) cre] error unit)",defs=(G,W))
