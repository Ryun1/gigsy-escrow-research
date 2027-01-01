import glue4 as g
from combos import *
for n in (False,True):
    g.NAMED=n
    for t in ["(case v SND)","[SND v]","(case [#unConstrData v] SND)","SND","(case [#unConstrData (case [#unConstrData v] SND)] SND)"]:
        print(n,t,g.cost(g.tx(t),1),g.cost(g.tx(t),.5))
