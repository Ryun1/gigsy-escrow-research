import gen; from gen import *
L.clear()
END='(\\ _ m z [(case m z) z])'
MU=f'[(\\ g [{WR} [(case {S} g) g unit]]) [(\\ h (case {K} [h h])) %s]]'
HIT='(\\ m z _ [k [#headList m] m z])'
# q1: after a hit the next signer meets the keys after the matched one first (k), with itself still on the list, so a miss there tries it again on all keys. A second hit waits for an argument: a value.
L['q1']=CT(MU%f'(\\ h x n y [(\\ k (case EQ [k y] {HIT})) (case n [h h] {END})])')
# q2: the same, the walk built beforehand
L['q2']=CT(MU%f'(\\ h x n [(\\ k y (case EQ [k y] {HIT})) (case n [h h] {END})])')
# q3: k only on a hit, the rest of the walk written twice
L['q3']=CT(MU%f'(\\ h x n y (case EQ [(case n [h h] {END}) y] {HIT.replace("[k ","[(case n [h h] "+END+") ")}))')
if __name__=='__main__':
    for n,p in L.items(): (W/f'{n}.src').write_text(p.replace('EQ',B)+'\n')
