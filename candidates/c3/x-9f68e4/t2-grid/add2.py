import gen; from gen import *
L.clear()
KK=lambda t:f'[(\\ l {t}) {K}]'
# r*: signers outside, keys inside; y is the signer, handed on last
L['r4']=CT(KK(f'[(\\ h [(\\ g [{WR} (case (case {S} g) g)]) (case l [h h])]) (\\ h x n y (case EQ [(case n [h h] (\\ _ m (case m (case l [h h])))) y] (\\ m m)))]'))
P2S=P2.replace(K,S)
L['r1']=CT(f'[(\\ g {P2S}) [(\\ h (case {K} [h h])) (\\ h x n y (case EQ [(case n [h h] (\\ _ m z [(case m z) z])) y] (\\ m _ m)))]]')
for n,p in L.items(): (W/f'{n}.src').write_text(p.replace('EQ',B)+'\n')
