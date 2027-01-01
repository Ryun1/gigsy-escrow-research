from gen import S,K
O=("(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r0 ",")))\n")
BS="[#equalsByteString [#unBData p] [#unBData x]]"; D="[#equalsData p x]"
L={}
# merge: after a hit the next signer is tried on the keys after the hit first, then on all keys
L["m1"]="""[(\\ k [(case @S [k (\\ M x t p [(\\ C (case EQ [C p] (\\ r n [n C r]))) (case t [M M] (\\ _ r (case r [k M])))])])
   (\\ C r [C [#headList r] r (\\ _ _ unit)])])
 (\\ m (case @K [m m]))]"""
# keys bound once as three variables, no loop over the keys; the loop over signers rebuilds everything
L["s1"]="""[(\\ G [(\\ g [(\\ _ unit) (case (case @S g) g)]) [G G]])
 (\\ G (case @K (\\ x t (case t (\\ y u p r (case EQ (case EY (case EZ (case r [G G]) r) r) r))))))]"""
# rest-of-S found by a loop over S for each key (K outer), first S cell made once
L["k1"]="""[(\\ k [(\\ g [(\\ _ unit) (case (case @K g) g)]) [k (\\ M p r x (case EQ [(case r [M M] (\\ _ t (case t [k M]))) x] (\\ t t)))]])
 (\\ m (case @S [m m]))]"""
for n,b in L.items():
    for s,e in (("d",D),("b",BS)):
        t=b.replace("EQ",e).replace("EY",e.replace("x","y")).replace("EZ",e.replace(" x"," [#headList u]")).replace("@S",S).replace("@K",K)
        open(n+s+".src","w").write(O[0]+t+O[1])
