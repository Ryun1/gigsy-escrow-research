"""gen.py: writes the layouts of this folder (names in memo.md). SO = signers outside, KO = keys outside."""
from pathlib import Path
H=Path(__file__).parent
top=lambda b:f'(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r {b})))'
S='[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]'
sg=lambda b:f'(case (case [#unConstrData tx] (\\ _ [#dropList 8])) (\\ sg _ {b}))'
O='[#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]'
KO=lambda o:f'[#unListData (case [#unConstrData {o}] (\\ _ #headList))]'
K=KO(O)
opt=lambda b:f'(case (case [#unConstrData (case r (\\ _ #headList))] #dropList) (\\ o _ {b}))'
T='[#equalsByteString [#unBData x] [#unBData y]]'; TD='[#equalsData x y]'; W='(\\ _ unit)'
let=lambda n,v,b:f'[(\\ {n} {b}) {v}]'
P={}
# E: the end of the keys is a named function
P['e1']=top(let('l',K,let('E','(\\ h m (case m (case l [h h])))',let('F',f'[E (\\ h x n y (case {T} [(case n [h h] (\\ _ [E h])) y] (\\ m m)))]',f'[{W} [F [F {S}]]]'))))
def e2(LIST,OUT,t=T): return let('E',f'(\\ h _ m (case m [(case {LIST} h) h]))',let('F',f'[E (\\ x n h y (case {t} [(case n h E) h y] (\\ m m))) unit]',f'[{W} [F [F {OUT}]]]'))
P['e2']=top(let('l',K,e2('l',S)))
P['e2-dig']=top(e2(K,S))
P['e2-opt']=top(opt(e2(KO('o'),S)))
P['e2-ko']=top(sg(e2('[#unListData sg]',K)))
P['e2-ko-dig']=top(e2(S,K))
P['e2-ko-d']=top(sg(e2('[#unListData sg]',K,TD)))
P['e2-ko-dig-d']=top(e2(S,K,TD))
# v2b relatives: the first key's closure t waits on the stack
def v(B,main=None,pre=lambda b:b): return top(pre(let('t',B,main or f'[{W} [(case [(case {S} t) t] t) t]]')))
st=lambda body:f'[(\\ s (case {K} [s s])) {body}]'
END='(\\ _ m t [(case m t) t])'; HIT='(\\ m t m)'
P['v-share']=v(st(f'(\\ s x n y (case {T} [(case n [s s] (\\ _ e)) y] {HIT}))'),f'[{W} [e [e {S} t] t]]',lambda b:let('e','(\\ m t [(case m t) t])',b))
P['v-chain']=v(st(f'(\\ s x n [(\\ q y (case {T} [q y] {HIT})) (case n [s s] {END})])'))
P['v-chain-eq']=v(st(f'(\\ s x n [(\\ q f y (case [f [#unBData y]] [q y] {HIT})) (case n [s s] {END}) [#equalsByteString [#unBData x]]])'))
P['v-count']=v(st(f'(\\ s x n y (case {T} [(case n [s s] {END}) y] (\\ m t _ [(case m t) t])))'),f'[{W} [(case {S} t) t unit]]')
P['v-pass']=v(st(f'(\\ s x n t y (case {T} [(case n [s s] (\\ _ _ m (case m [t t]))) t y] (\\ m m)))'),f'[{W} (case (case {S} [t t]) [t t])]')
P['v-last']=v(f'[(\\ b [(case {K} b) b]) (\\ x n s y (case {T} [(case n s (\\ _ _ m t [(case m t) t])) s y] {HIT}))]')
# r4 relatives
r4=lambda body,main:top(let('l',K,let('h',body,let('g','(case l [h h])',main))))
M2=f'[{W} (case (case {S} g) g)]'
P['r-count']=r4(f'(\\ h x n y (case {T} [(case n [h h] (\\ _ m (case m (case l [h h])))) y] (\\ m _ (case m (case l [h h])))))',f'[{W} [(case {S} g) unit]]')
P['r-cell']=top(f'(case {K} (\\ a q '+let('h',f'(\\ h x n y (case {T} [(case n [h h] (\\ _ m (case m [h h a q]))) y] (\\ m m)))',let('g','[h h a q]',M2))+'))')
P['r-list']=top(let('l',K,let('h',f'(\\ h k y (case k (\\ x n (case {T} [h h n y] (\\ m m))) (\\ m (case m [h h l]))))',let('g','[h h l]',M2))))
P['r-eq']=top(let('l',K,let('p','(\\ h y [(case l [h h]) [#equalsByteString [#unBData y]]])',let('g',f'[p (\\ h x n f (case [f [#unBData x]] [(case n [h h] (\\ _ m (case m [p h]))) f] (\\ m m)))]',M2))))
# keys kept by being turned round: a miss puts the key on a second list, the end walks that one
P['turn']=top(let('g',f'[(\\ h [(case {K} [h h]) nil]) (\\ h x n a y (case {T} [(case n [h h] (\\ a _ m (case m [(case a [h h]) n]))) [#mkCons x a] y] (\\ m m)))]',M2))
# outer loop in charge
P['o-pred']=top(let('t',st(f'(\\ s x n y (case {T} [(case n [s s] (\\ _ false)) y] true))'),let('g','[(\\ o [o o]) (\\ o y m (case [t y] (case m [o o]) m))]',M2)))
P['o-push']=top(let('t',st(f'(\\ s x n y (case {T} [(case n [s s] (\\ _ m q (case m q))) y] (\\ m _ m)))'),let('g','[(\\ o [o o]) (\\ o y m [t y m [o o]])]',M2)))
P['o-fold']=top(let('t',st(f'(\\ s x n y (case {T} [(case n [s s] (\\ _ z z)) y] [#dropList 1]))'),f'(case [(\\ o (case {S} [o o])) (\\ o y m [t y (case m [o o] r)])] error unit)'))
# three keys, no loop
P['three']=top(let('u',f'(\\ x q y (case {T} [q y] {HIT}))',let('t',f'(case {K} (\\ a n [u a (case n (\\ b n [u b (case n (\\ d _ [u d {END}]))]))]))',f'[{W} [(case [(case {S} t) t] t) t]]')))
if __name__=='__main__':
    for n,s in P.items(): (H/f'{n}.src').write_text(s+'\n')
    print(*P)
