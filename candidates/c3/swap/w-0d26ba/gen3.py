"""tails handed on without a name, tried on every list of the 6,321 layout; writes d*.src"""
b=open("swap-6321.src").read().strip(); D={}
def sub(n,*ps):
    s=b
    for x,y in ps: assert s.count(x)==1,(n,x,s.count(x)); s=s.replace(x,y)
    D[n]=s
R="(case [#tailList [#unMapData [#headList [#dropList 8 t]]]] error "; RM="[#unMapData [#headList [#dropList 8 t]]]"
# the redeemers' tail goes to a function that refuses anything but an empty list
sub("d1",(R,f"(case {RM} (\\ _ (\\ q (case q error "),("])]))))))]]]","])])))))))))]]]"))
# rest of the outputs handed on: the miss takes it
sub("d2",("(\\ a v r (case","(\\ a v (case"),("(case r [s s])","(\\ r (case r [s s]))"),("(\\ _ _ _ unit)","(\\ _ _ _ _ unit)"))
# amount's list handed on to a comparison
sub("d3",("[#lessThanEqualsInteger [#unIData [#headList f3]] [#lookupCoin [#unBData p] [#unBData n] [#unValueData [#headList v]]]]","(case f2 (\\ n (\\ f3 [#lessThanEqualsInteger [#unIData [#headList f3]] [#lookupCoin [#unBData p] [#unBData n] [#unValueData [#headList v]]]])))"),("(case f2 (\\ n f3 (case [#tail","(case [#tail"),("])]))))))]]]","])]))))]]]"))
# both tests in one comparison of addresses
sub("d4",("(case [#equalsData a maker] false [#less","[#equalsData a (case [#less"),("[#unValueData [#headList v]]]])","[#unValueData [#headList v]]]] p maker)]"))
# the info by headList, so one leftover fewer
sub("d5",("(case [#tailList r] [o [o [o","[o [o [o"),("]]]))]]) (","]] (case r (\\ _ #headList))])]]) ("),("(\\ _ _ _ unit)","(\\ _ _ unit)"))
for n,s in D.items(): open(n+".src","w").write(s+"\n")
