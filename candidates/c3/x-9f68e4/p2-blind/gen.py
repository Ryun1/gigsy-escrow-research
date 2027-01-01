# builds variants of the swap from named parts
import sys
P=sys.argv[1]
def prog(E="(\\ k h (case (case [#unConstrData h] #dropList) k))", **o):
    d=dict(
     D="(case [#tailList r] [E [E [E (\\ m d z1 z2 z3 %s)]]])",
     walk="(case d (\\ p e (case e (\\ n g %s))))", amt="[#headList g]", n="n",
     eqf="(case (case [#equalsData a m] false LE) NEXT DONE)",
     OUT="[#unListData (case v (\\ u #headList))]")
    d.update(o)
    LE="[#lessThanEqualsInteger [#unIData %s] [#lookupCoin [#unBData p] [#unBData %s] [#unValueData [#headList w]]]]"%(d['amt'],d['n'])
    body=d['D']%(d['walk']%d['eqf'].replace("LE",LE).replace("NEXT","(case t [f f])").replace("DONE","(case [#tailList [#unMapData [#headList [#dropList 8 v]]]] error unit)"))
    return "(let (E %s) [E [E (\\ x v r (let (f (\\ f [E (\\ a w t %s)])) (case %s [f f])))]])"%(E,body,d['OUT'])
V={
'a':{},
'b':dict(walk="(case d (\\ p e %s))",amt="(case e (\\ y #headList))",n="[#headList e]"),
'c':dict(D="[E [E [E (\\ m d z1 z2 %s)]] (case r (\\ y #headList))]"),
'd':dict(D="[E [E [E (\\ m d z1 z2 %s)]] (case r (\\ y #headList))]",walk="(case d (\\ p e %s))",amt="(case e (\\ y #headList))",n="[#headList e]"),
}
for k,o in V.items(): open(f"{P}/g-{k}.src","w").write(prog(**o)+"\n")
