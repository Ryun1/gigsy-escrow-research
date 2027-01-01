"""gen3.py: the one bit of memory taken from the signers' order, and the last signer retried for ever"""
from gen2 import *
hit='(\\ m _ (case m q))'
B=f'(\\ x n h y [(\\ q (case {T} [q y] {hit})) [(case n h p) h]])'
two=lambda e:top(let('g',f'(\\ h [(case {K} h) h])',let('p',e,f'[{W} [(case {S} [g {B}]) unit]]')))
P={'UNSAFE-last-again':two('(\\ h y l (case l [g h] [g h y l]))'),
 'sorted':two('(\\ h y l (case l (\\ a r [g h a (case [#lessThanByteString [#unBData y] [#unBData a]] r [#mkCons y r])]) [g h y l]))'),
 'UNSAFE-asc-g':two('(\\ h _ l (case l [g h]))')}
for n,s in P.items(): (H/f'{n}.src').write_text(s+'\n')
