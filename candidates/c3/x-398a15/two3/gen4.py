"""gen4.py: fourth lot, the batch gap allowed: the second signer starts at the keys AFTER the one that matched"""
from gen import *
P={}
p=lambda b,m:top(let('p',f'(\\ h (case {K} [h h]))',let('g',f'[p {b}]',m)))
RE='(\\ _ m (case m [p h]))'
one=lambda b:top(let('p',f'(\\ h (case {K} [h h]))',f'[{W} [(case {S} [p {b}]) unit]]'))
# wrong for keys that aren't in the signers' order: the second signer is lost if his key comes before the first one's
for s,t in (('',T),('-d',TD)):
    P['UNSAFE-asc'+s]=one(f'(\\ h x n y [(\\ q (case {t} [q y] (\\ m _ (case m q)))) (case n [h h] {RE})])')
    P['UNSAFE-asc-chain'+s]=one(f'(\\ h x n [(\\ q y (case {t} [q y] (\\ m _ (case m q)))) (case n [h h] {RE})])')
    P['UNSAFE-asc-in'+s]=one(f'(\\ h x n y (case {t} [(case n [h h] {RE}) y] (\\ m _ (case m (case n [h h])))))')
    P['gap-p'+s]=p(f'(\\ h x n y (case {t} [(case n [h h] {RE}) y] (\\ m m)))',M2)
if __name__=='__main__':
    for n,s in P.items(): (H/f'{n}.src').write_text(s+'\n')
    print(*P)
