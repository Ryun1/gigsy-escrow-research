"""Writes this folder's layouts. EQ on bytes, and with suffix d on Data."""
from pathlib import Path
W=Path(__file__).parent
B='[#equalsByteString [#unBData x] [#unBData y]]'; D='[#equalsData x y]'
K='[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]'
CT='(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r %s)))'
S8='(case (case [#unConstrData tx] (\\ _ [#dropList 8])) (\\ s _ %s))'
G='(\\ x m z [(\\ h [(case %s h) h]) (\\ y n h (case EQ [(case n h (case m z)) h] m))])'
TOP='[(\\ g [(\\ _ unit) [(case [(case %s g) g] g) g]]) %s]'
S='[#unListData s]'
L={}
# control
L['c0']=CT%(S8%(TOP%(K,G%S)))
# A: no inner function at all: the outer one takes the signers left as its last argument, the rest handed on unnamed
L['a1']=CT%(S8%(f'[(\\ f [(\\ _ unit) [(case [(case {K} f) f {S}] f) f {S}]]) (\\ x m z l (case l (\\ y (case EQ [z x m z] (\\ _ m))) [(case m z) z {S}]))]'))
# B: everything opened by one opener, context and transaction with nothing named; signers read per key (b1) or caught (b2)
O='(\\ k x (case (case [#unConstrData x] #dropList) k))'
INF='[[o [o (\\ d _ _ (case [#unListData d] g))]] (case r (\\ _ #headList))]'
top='[(\\ g [(\\ _ unit) [(case ['+INF+' g] g) g]]) %s]'
L['b1']=f'[(\\ o [o [o (\\ _ t r {top%(G%"[#unListData [#headList [#dropList 7 t]]]")})]]) {O}]'
L['b2']=f'[(\\ o [o [o (\\ _ t r (case [#dropList 7 t] (\\ s _ {top%(G%S)})))]]) {O}]'
# C: signers dug out for every key, nothing caught
L['c1']=CT%(TOP%(K,G%'[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]'))
# D: the phase is how many arguments are still waiting; unit with arguments left is a refusal
L['d1']=CT%(S8%(f'[(\\ g [(case {K} g) g g (\\ _ _ unit) g]) (\\ x m w z [(\\ h (case {S} [h h])) (\\ h y n (case EQ (case n [h h] [(case m z) w z]) (case m w unit)))])]'))
for n,p in L.items():
    (W/f'{n}.src').write_text(p.replace('EQ',B)+'\n'); (W/f'{n}d.src').write_text(p.replace('EQ',D)+'\n')
