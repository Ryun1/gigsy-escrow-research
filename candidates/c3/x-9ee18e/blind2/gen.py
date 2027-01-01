# builds a program from the shared opening and a body using S (expression) and K (expression)
S="[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]"
K="[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r0 (\\ _ #headList))] #dropList)]] (\\ _ #headList))]"
def prog(body): return "(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r0 "+body.replace("@S",S).replace("@K",K)+")))\n"
B={}
B["e1"]="""[(\\ K [(\\ M [(\\ g [(\\ _ unit) (case (case @S g) g)]) (case K [M M])])
 (\\ M x t p (case [#equalsData p x] [(case t [M M] (\\ _ r (case r (case K [M M])))) p] (\\ r r)))]) @K]"""
B["e2"]="""[(\\ G [(\\ g [(\\ _ unit) (case (case @S g) g)]) [G G]])
 (\\ G [(\\ M (case @K [M M])) (\\ M x t p (case [#equalsData p x] [(case t [M M] (\\ _ r (case r [G G]))) p] (\\ r r)))])]"""
B["e3"]="""[(\\ M [(\\ g [(\\ _ unit) (case [(case @S g) g] g g)]) (case @K [M M])])
 (\\ M x t p (case [#equalsData p x] [(case t [M M] (\\ _ r g [(case r g) g])) p] (\\ r g r)))]""".replace("(case [(case @S g) g] g g)","[(case [(case @S g) g] g) g]")
B["t1"]="""[(\\ K [(\\ T [T [T (\\ _ unit)] @S]) (\\ n [(\\ A [A A]) (\\ A l (case l (\\ p [(\\ M (case K [M M])) (\\ M x t (case [#equalsData p x] (case t [M M] [A A]) n))])))])]) @K]"""
B["UNSAFE-r1"]="""[(\\ K [(\\ G (case @S [G G])) (\\ G p r [(\\ v [(\\ M (case K [M M])) (\\ M x t (case [#equalsData p x] (case t [M M] v) (case v unit false)))]) (case r [G G] true)])]) @K]"""
if __name__=="__main__":
    for k,v in B.items(): open(k+".src","w").write(prog(v))
