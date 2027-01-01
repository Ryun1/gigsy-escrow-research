"""gen2.py: second lot: absorbing hits (no loop over the keys), chains on Data, the list handed on"""
from gen import *
P={}
TM='[#equalsByteString [#unBData x] [#unBData [#headList k]]]'
# a hit gives back the signers' list k, whose own head hits again in the next frame; a miss gives the rest of the keys
def fr(t): return top(let('l',K,let('F','[(\\ g [g g]) (\\ g k '+let('b',f'(\\ x n (case {t} n k))','(case (case (case (case l b) b) b) (\\ _ m m) [g g [#tailList k]])')+')]',f'[{W} [F [F {S}]]]')))
P['absorb']=fr(TM); P['absorb-d']=fr('[#equalsData x [#headList k]]')
P['absorb-y']=top(let('l',K,let('g',f'(\\ y m z '+let('b',f'(\\ x n (case {T} n (constr 0 y n)))','(case (case (case (case l b) b) b) (\\ _ _ m) [(case m z) z])')+')',f'[{W} [(case [(case {S} g) g] g) g]]')))
P['v-chain-d']=v(st(f'(\\ s x n [(\\ q y (case {TD} [q y] {HIT})) (case n [s s] {END})])'))
P['v-chain-eq-d']=v(st(f'(\\ s x n [(\\ q f y (case [f y] [q y] {HIT})) (case n [s s] {END}) [#equalsData x]])'))
P['l-handed']=top(let('p','(\\ l h (case l [h l h]))',let('g',f'[p {K} (\\ h l x n y (case {T} [(case n [h l h] (\\ _ m (case m [p l h]))) y] (\\ m m)))]',M2)).replace('[h l h]','[h h l]').replace('(\\ h l x n y','(\\ h l x n y'))
# as v2b, the list of keys itself on the stack instead of the closure
P['l-stack']=top(let('h',f'(\\ h x n y (case {T} [(case n [h h] (\\ _ m l [(case m (case l [h h])) l])) y] (\\ m l m)))',let('l',K,let('g','(case l [h h])',f'[{W} [(case [(case {S} g) l] g) l]]'))))
if __name__=='__main__':
    for n,s in P.items(): (H/f'{n}.src').write_text(s+'\n')
    print(*P)
