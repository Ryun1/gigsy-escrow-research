"""gen.py: writes the two-of-three designs of this folder. K keys, S signers, on Data."""
from pathlib import Path
H=Path(__file__).resolve().parent
K='[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]'
S='[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]'
T='[#equalsData x y]'
top=lambda b:f'(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r {b})))\n'
P={}
# A: a hit swaps the two lists. (outer o, then z for ever) x (all of i); hit: outer n then i for ever, inner m
P['transpose']=top(f'[(\\ _ unit) [(\\ d [d d {K} unit {S} unit]) (\\ d i z o (case o (\\ y m [(\\ w (case i [w w])) (\\ w x n (case {T} (case n [w w] [d d i z m]) (\\ _ [d d m i n])))]) [d d i z z]))]]')
P['transpose-e']=top(f'[(\\ _ unit) [(\\ d [d d {K} unit {S} unit]) (\\ d i z o [(\\ e (case o (\\ y m [(\\ w (case i [w w])) (\\ w x n (case {T} (case n [w w] [e m]) (\\ _ [d d m i n])))]) [e z])) [d d i z]])]]')
# the dual: keys outside first; a hit: outer the signers after it, then all signers for ever, inner the later keys
P['transpose-ko']=top(f'[(\\_ unit) [(\\ d [d d {S} unit {K} unit]) (\\ d i z o (case o (\\ y m [(\\ w (case i [w w])) (\\ w x n (case {T} (case n [w w] [d d i z m]) (\\ _ [d d m i n])))]) [d d i z z]))]]'.replace('(\\_','(\\ _'))
# B: three keys on the stack: a key that is not signed goes under the rest and comes back; signers for ever
def b(u,hit,sig):
    q=f'(\\ x n h y [(\\ q (case {T} [q y] {hit})) [(case n h p) h]])'
    p=f'(\\ h y u [(\\ g [(case u g g) y]) [(case {sig} h) h]])'
    return f'[(\\ p [(\\ _ unit) [p {q} unit {K} {u}]]) {p}]'
P['UNSAFE-comeback-1']=top(b('',f'(\\ m _ (case m q q))',S))
P['UNSAFE-comeback']=top(b('unit unit',f'(\\ m _ _ (case m q q))',S))
P['UNSAFE-comeback-s']=top(f'[(\\ s '+b('unit unit',f'(\\ m _ _ (case m q q))','s')+f') {S}]')
# C: only two of the three keys can be the first hit: the wrap swaps the two on top of the stack
def c(X,Y,Z,hit,sig):
    q=f'(\\ x n h y [(\\ q (case {T} [q y] {hit})) [(case n h p) h]])'
    p=f'(\\ h a b [(case {sig} h) h b a])'
    return f'[(\\ p (case {K} (\\ i t (case t (\\ j u [(\\ _ unit) [p {q} {X} {Y} unit {Z}]]))))) {p}]'
L='[#headList u]'
P['swap2-natural']=top(c('j','i',L,'(\\ b _ [q b])',S))
P['swap2-bca']=top(c(L,'j','i','(\\ b _ [q b])',S))
P['swap2-far']=top(c('i','j',L,'(\\ b _ c [q c b])',S))
P['swap2-far-s']=top(f'[(\\ s '+c('i','j',L,'(\\ b _ c [q c b])','s')+f') {S}]')
P['swap2-bca-s']=top(f'[(\\ s '+c(L,'j','i','(\\ b _ [q b])','s')+f') {S}]')
# E: every signer goes round the keys twice, SELF = C(C(next signer, SELF))
C=f'(\\ e [(\\ h (case k [h h])) (\\ h x n y [(\\ q (case {T} [q y] (\\ m _ (case m q)))) (case n [h h] e)])])'
P['twice-self']=top(f'[(\\ k [(\\ g [(\\ _ unit) [(\\ a (case {S} [a a])) (\\ a [g [g (\\ _ m (case m [a a]))]]) unit]]) {C}]) {K}]')
if __name__=='__main__':
    for n,s in P.items(): (H/f'{n}.src').write_text(s)
