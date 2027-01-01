import re
W="W (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
O="O (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
PAY="[W [#equalsData [#constrData %s [#mkCons w [#mkCons [O (\\ _ #headList) [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]] [#mkCons [#constrData tag extra] closed]]]]] (case tx (\\ _ #headList))]"
LTE="[#lessThanEqualsInteger [#unIData %s] [#unIData [#headList dl]]]"
SK="(let (%s %s) [O [O (\\ ins tx cr (case cr (\\ red more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl _ _ (case [#dropList 6 tx] [O [O (\\ bnd closed _ u (case [(case [#unConstrData red] (\\ tag fields (case fields (\\ w extra AWARD) REFUND))) [#unMapData (case u [W [#equalsData cre]])]] error unit))]]))]]))]))))]])"%(W,O)
F1="(case [#unConstrData %s] (\\ _ #headList))"
aw={'a':"(case [#equalsData cre [%s (case [#unConstrData %s] #dropList)]] #tailList)"%(PAY%'tag',F1%'w'),
    'b':"[O (\\ c _ (case [#equalsData cre [%s (case [#unConstrData c] #dropList)]] #tailList)) w]"%(PAY%'tag')}
rf={'a':"(case %s (\\ _ tag))"%(LTE%(F1%'bnd')),
    'b':"[O (\\ s _ (case %s (\\ _ tag))) bnd]"%(LTE%'s'),
    'c':"[O (\\ s _ _ (case %s tag)) bnd]"%(LTE%'s')}
for i in aw:
    for j in rf: open(f"g1{i}{j}.src",'w').write(SK.replace('AWARD',aw[i]).replace('REFUND',rf[j])+"\n")
