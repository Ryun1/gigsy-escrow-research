from gen import S,K
O1=("(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r0 ",")))\n")
O2=("(\\ c (case [#unConstrData c] (\\ _ l (case l (\\ tx r0 ",")))))\n")
def body(eq,nil="(\\ _ r (case r [k M]))"):
    return """[(\\ k [(\\ g [(\\ _ unit) (case (case @S g) g)])
  [k (\\ M x t p (case EQ [(case t [M M] NIL) p] (\\ r r)))]])
 (\\ m (case @K [m m]))]""".replace("EQ",eq).replace("NIL",nil).replace("@S",S).replace("@K",K)
D="[#equalsData p x]"; BS="[#equalsByteString [#unBData p] [#unBData x]]"
P={"f1":(O1,D),"f2":(O2,D),"f3":(O1,BS),"f4":(O2,BS)}
if __name__=="__main__":
    for k,(o,e) in P.items(): open(k+".src","w").write(o[0]+body(e)+o[1])
