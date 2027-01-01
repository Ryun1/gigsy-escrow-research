from gen1 import *
MAP="[#unMapData (case u [W [#equalsData cre]])]"
OLD="(case [(case [#unConstrData red] (\\ tag fields (case fields (\\ w extra AWARD) REFUND))) %s] error unit)"%MAP
assert OLD in SK
NEW="(case (case %s (\\ _ tail (case [#unConstrData red] (\\ tag fields (case fields (\\ w extra AWARD) REFUND))))) error unit)"%MAP
A=aw['a'].replace('#tailList)','tail)'); R="(case %s tag)"%(LTE%(F1%'bnd'))
open('t-ennyw-a1.src','w').write(SK.replace(OLD,NEW).replace('AWARD',A).replace('REFUND',R)+"\n")
# tom's (case kt tag) on o1-trap
AK="(case [#equalsData cre (case [#unConstrData %s] (\\ kt %s))] #tailList)"%(F1%'w',PAY%'(case kt tag)')
open('t-tom-o1.src','w').write(SK.replace('AWARD',AK).replace('REFUND',rf['a'])+"\n")
# iamwilco's three checks on o1's skeleton: T by dispatch, K in the constructor, F by (case extra error ..)
AI="(case extra error (case [#equalsData cre (case [#unConstrData %s] (\\ kt %s))] #tailList))"%(F1%'w',PAY%'kt')
open('t-iam-o1.src','w').write(SK.replace('(case fields (\\ w extra AWARD) REFUND)','(case tag (case fields (\\ w extra AWARD)) (case %s (\\ _ fields)))'%(LTE%(F1%'bnd'))).replace('AWARD',AI)+"\n")
