from gen_m import *
B1=B[B.index("[O [O"):]
def wr(n,why,t): open(n+".src","w").write(f"; {why}\n(let ({W} {O})\n{t}")
rb="[#lessThanEqualsInteger [#unIData c] [#unIData [#headList dl]]]"; assert B1.count(rb)==1
wr("abl-a","best-10289 without the refund's test",B1.replace(" "+rb,""))
wr("abl-b","abl-a, the second choice by tag gone too",B1.replace(" "+rb,"").replace("(case tag red low)","red"))
x=B1.replace(" "+rb,"").replace("(case tag red low)","red"); wr("abl-c","abl-b, the range not opened",x.replace("[O (\\ low _ u (case","(\\ _ u (case",1).replace("error unit))])","error unit)))",1))
p=B1.index("[#equalsData cre (case [#unC"); rf=B1.replace(B1[p:bal(B1,p)],"error"); wr("abl-r","best-10289 without the award's test",rf)
wr("abl-s","abl-r, the second choice by tag gone too",rf.replace("(case tag red low)","low"))
