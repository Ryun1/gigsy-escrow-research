import gen; from gen import *
LL=lambda t:f'[(\\ l {t}) {S}]'
L.clear()
# n4: n3 with the list opened once and named
L['n4']=CT(LL(f'[(\\ h [(\\ g [{WR} (case (case {K} g) g)]) (case l [h h])]) (\\ h y n x (case EQ [(case n [h h] (\\ _ m (case m (case l [h h])))) x] (\\ m m)))]'))
# n5: n1 with h last
L['n5']=CT(f'[(\\ g {P2}) [(\\ h [(case {S} h) h]) (\\ y n h x (case EQ [(case n h (\\ _ _ m z [(case m z) z])) h x] (\\ m _ m)))]]')
# n6: the end of the signers takes the key away: E without names of its own, z before m
L['n6']=CT(f'[(\\ g {P2}) [(\\ h (case {S} [h h])) (\\ h y n x (case EQ [(case n [h h] (\\ x m z [(case m z) x])) x] (\\ m _ m)))]]')
for n,p in L.items(): (W/f'{n}.src').write_text(p.replace('EQ',B)+'\n')
