import sys
D="candidates/w15/"
S="(let (search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])) open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) "
VAL="[open (\\ _ #headList) [search [open (\\ r res (case [#equalsData own r] false (constr 1 res)))] ins]]"
def pay(c,tail): return "[search [#equalsData [#constrData %s [#mkCons w [#mkCons %s %s]]]] (case txr (\\ _ #headList))]"%(c,VAL,tail)
def aw(c,tail,end): return "(case [#equalsData (case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt %s)) poster] %s)"%(pay(c,tail),end)
LEQ="(case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] tag)"
def prog(dlb,rng,inner): return S+"[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl %s (case [#dropList 6 txr] %s))]]))]))))]])"%(dlb,rng%inner)
MAP="[#unMapData (case g [search [#equalsData poster]])]"
if __name__=="__main__":
    P1=prog("_ _","[open [open (\\ bnd closed _ g %s)]]","(case (case "+MAP+" (\\ _ rest (case [#unConstrData red] (\\ tag fields (case fields (\\ w extra "+aw("kt","[#mkCons [#constrData tag extra] closed]","rest")+") [open (\\ s _ "+LEQ+") bnd]))))) error unit)")
    E1=prog("nil _","[open [open (\\ bnd closed _ g %s)]]","(case [(case "+MAP+" (\\ _ (case [#unConstrData red] (\\ tag fields (case fields (\\ w "+aw("kt","[#mkCons [#constrData tag nil] closed]","#chooseList")+") (\\ _ [open (\\ s _ "+LEQ+")])))))) bnd] error unit)")
    open(D+"UNSAFE-P1.src","w").write(P1); open(D+"e1mine.src","w").write(E1)
