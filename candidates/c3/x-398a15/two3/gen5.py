"""gen5.py: fifth lot, the batch gap allowed. Exact ones start with gap-"""
from gen import *
P={}
pp=lambda h,m:top(let('p',f'(\\ h (case {K} [h h]))',let('g',f'[p {h}]',m)))
RE='(\\ _ m (case m [p h]))'
one=lambda b:top(let('p',f'(\\ h (case {K} [h h]))',f'[{W} [(case {S} [p {b}]) unit]]'))
for s,t in (('',T),('-d',TD)):
    # the second signer tries the keys after the first one's; the list handed on still holds him, so the end of the keys tries him again against all of them
    P['gap-after'+s]=one(f'(\\ h x n y [(\\ q (case {t} [q y] (\\ m _ [q [#headList m] m]))) (case n [h h] {RE})])')
    # the same with the end as a function that takes h, y and the rest
    P['gap-after-e'+s]=top(let('E',f'(\\ h _ m (case m [(case {K} h) h]))',f'[{W} [E (\\ x n h y [(\\ q (case {t} [q y] (\\ m _ [q [#headList m] m]))) [(case n h E) h]]) unit {S} unit]]'))
    # the walk is given the signers' list and opens it for every key: a hit is a name, main is [g [g S]]
    P['gap-open'+s]=top(let('p',f'(\\ h (case {K} [h h]))',let('g',f'[p (\\ h x n k (case k (\\ y m (case {t} [(case n [h h] (\\ _ [p h m])) k] m))))]',f'[{W} [g [g {S}]]]')))
    P['gap-one'+s]=pp(f'(\\ h x n y (case {t} [(case n [h h] {RE}) y] (\\ m g (case m g))))',f'[{W} [(case {S} g) g]]')
    P['gap-e1'+s]=top(let('E',f'(\\ h m (case m (case {K} [h h])))',let('F',f'[E (\\ h x n y (case {t} [(case n [h h] (\\ _ [E h])) y] (\\ m m)))]',f'[{W} [F [F {S}]]]')))
if __name__=='__main__':
    for n,s in P.items(): (H/f'{n}.src').write_text(s+'\n')
    print(*P)
