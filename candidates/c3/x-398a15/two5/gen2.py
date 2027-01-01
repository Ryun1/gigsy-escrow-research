"""gen2.py: second lot: whole-list state, endless ends, two bodies from one function"""
from gen import *
O=f'(\\ h (case {K} [h h]))'
P={}
old=lambda B:top(let('p',O,f'[{W} [(case {S} [p {B}]) unit]]'))
body=lambda e,hit='(\\ m _ (case m q))':f'(\\ h x n y [(\\ q (case {T} [q y] {hit})) (case n [h h] {e})])'
P['UNSAFE-endless-lazy']=top(let('p',f'(\\ h y [(case {K} h) h y])',f'[{W} [(case {S} [p (\\ x n h y [(\\ q (case {T} [q y] (\\ m _ (case m q)))) [(case n h p) h]])]) unit]]'))
P['UNSAFE-endless-old']=old(body('[p h]'))
P['UNSAFE-endless-old-lazy']=old(body('(\\ y [p h y])'))
# the list with the current signer in front is handed on; the end uses the rest seen by the round that made it: right after a hit at the last key, wrong after one at the second
P['UNSAFE-env']=top(let('p',O,f'[{W} [p (\\ h x n k (case k (\\ y m [(\\ q (case {T} [q k] (\\ _ [q m]))) (case n [h h] (\\ _ [p h m]))]))) {S} unit]]'))
# the same, the end handed the list of the round of the hit: right
P['env-rest']=top(let('p',f'(\\ h l [(case {K} [h h]) l [#tailList l]])',f'[{W} [p (\\ h x n k (case k (\\ y m [(\\ q (case {T} [q k] (\\ _ _ [q m m]))) (case n [h h] (\\ _ [p h]))]))) {S} unit]]'))
# only the first round of a hit uses the later keys, one comparison; a miss there starts again from all keys: two bodies from one function b(what a hit does)
P['two-bodies']=top(let('p',O,let('b',f'(\\ a h x n y (case {T} [(case n [h h] (\\ _ m (case m [p h]))) y] [a n]))',f'[(case {S} [p [b (\\ n m [[(case n [[b (\\ _ _ unit)] [b (\\ _ _ unit)]] (\\ _ m (case m [p [b (\\ _ _ unit)]]))) [#headList m]] m])]])]')))
# keys outside, signers' cell carried: hit at the first signer drops him
P['peek-old-inline']=old(f'(\\ h x n y (case {T} [(case n [h h] (\\ _ m (case m [p h]))) y] (\\ m _ [(case n [h h] (\\ _ m (case m [p h]))) [#headList m] m])))')
if __name__=='__main__':
    for n,s in P.items(): (H/f'{n}.src').write_text(s+'\n')
    print(*[f'{n}.src' for n in P])
