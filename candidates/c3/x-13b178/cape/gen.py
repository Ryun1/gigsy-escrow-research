"""gen.py: multisig algorithms found outside, written as two-of-three programs. K = keys list, S = signers list."""
from pathlib import Path
H=Path(__file__).resolve().parent
S='[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]'
K='[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]'
top=lambda b:f'(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r {b})))'
let=lambda n,v,b:f'[(\\ {n} {b}) {v}]'
D=lambda a,b:f'[#equalsData {a} {b}]'
B=lambda a,b:f'[#equalsByteString [#unBData {a}] [#unBData {b}]]'
P={}
for s,E in (('-d',D),('',B)):
    has=lambda no,yes:f'(\\ k (case {S} [(\\ g [g g]) (\\ g x n (case {E("x","k")} (case n [g g] {no}) {yes}))]))'
    has=lambda no,yes:f'(\\ k [(\\ g (case {S} [g g])) (\\ g x n (case {E("x","k")} (case n [g g] {no}) {yes}))])'
    # 1 Miniscript andor(X,or(Y,Z),and(Y,Z)): the first key decides whether the others are joined by OR or AND
    P['andor'+s]=top(let('h',has('false','true'),f'(case {K} (\\ a n (case n (\\ b n (case n (\\ d _ (case (case [h a] (case [h b] false [h d]) (case [h b] [h d] true)) error unit)))))))'))
    # the same, "if the first two agree, that's the answer, else the third" (majority)
    # 2 count over the keys, then compare (Aiken list.count, Splash, Tezos generic, TEAL, SimplicityHL p2ms)
    P['count'+s]=top(let('h',has('0','1'),f'(case [(\\ g [g g]) (\\ g l (case l (\\ x n [#addInteger [h x] [g g n]]) 0)) {K}] error error unit unit)'))
    # 3 threshold counted down with early exit (Anastasia has_enough_signers): the threshold is a function waiting for hits
    P['down'+s]=top(let('h',has('false','true'),f'[(\\ g (case {K} [g g])) (\\ g x n t (case [h x] (case n [g g] (\\ _ error)) (case t (case n [g g] (\\ _ error)) (\\ _ unit)) ))  false]'))
    # 4 filter, then the second element must be there (Plutarch pfilter + length): list of keys that signed
    P['filter'+s]=top(let('h',has('false','true'),f'[(\\ _ unit) (case [(\\ g [g g]) (\\ g l (case l (\\ x n [(\\ q (case [h x] q [#mkCons x q])) [g g n]]) nil)) {K}] (\\ _ #headList))]'))
    # 5 one flat walk over all pairs, summing equalities, no early stop (Rue contains: fold with OR)
    P['flat'+s]=top(let('p',f'(\\ h (case {K} [h h]))',f'(case [(\\ g [g g]) (\\ g l (case l (\\ y m [[p (\\ h x n t [(case n [h h] (\\ t t)) (case {E("x","y")} t [#addInteger 1 t])])] [g g m]]) 0)) {S}] error error unit unit)'))
    # 6 miss allowance: at most one key may miss (dual); keys outside; the allowance is false once, then used up
    P['miss'+s]=top(let('h',has('false','true'),f'[(\\ g (case {K} [g g])) (\\ g x n t [(case n [g g] (\\ _ unit)) (case [h x] (case t error false) t)]) true]'))
for n,s in P.items(): (H/f'{n}.src').write_text(s+'\n')
Q={}
for s,E in (('-d',D),('',B)):
    # the threshold loops with the member test written in place
    inl=lambda no,yes,x='x':f'[(\\ g (case {S} [g g])) (\\ g y n (case {E("y",x)} (case n [g g] {no}) {yes}))]'
    Q['down'+s]=top(f'[(\\ g (case {K} [g g])) (\\ g x n t (case {inl("false","true")} [(case n [g g] (\\ _ error)) t] (case t [(case n [g g] (\\ _ error)) true] unit)))  false]')
    Q['count-in'+s]=top(f'(case [(\\ g [g g]) (\\ g l (case l (\\ x n [#addInteger {inl("0","1")} [g g n]]) 0)) {K}] error error unit unit)')
    Q['miss-in'+s]=top(f'[(\\ g (case {K} [g g])) (\\ g x n t [(case n [g g] (\\ _ unit)) (case {inl("false","true")} (case t error false) t)]) true]')
    # miss allowance as a waiting function: a miss swaps "go on" for error-on-next
    Q['miss-fn'+s]=top(f'[(\\ g (case {K} [g g])) (\\ g x n t (case {inl("false","true")} (case t error [(case n [g g] (\\ _ unit)) false]) [(case n [g g] (\\ _ unit)) t])) true]')
# ordered walk with two cursors (Bitcoin CHECKMULTISIG, Safe, Anastasia drop_while), made exact by sorting the datum first (Rue insertion_sort)
bl=lambda a,b:f'[#lessThanByteString [#unBData {a}] [#unBData {b}]]'
ins=f'(\\ i l x (case l (\\ a r (case {bl("a","x")} [#mkCons x l] [#mkCons a [i i r x]])) [#mkCons x nil]))'
srt=f'[(\\ g [g g]) (\\ g l (case l (\\ a r [(\\ i [i i]) {ins} [g g r] a]) nil)) {K}]'
Q['merge']=top(f'[(\\ _ unit) (case [(\\ g [g g]) (\\ g k l (case k (\\ a r (case l (\\ y m (case {B("a","y")} (case {bl("a","y")} [g g k m] [g g r l]) [#mkCons a [g g r m]])) nil)) nil)) {srt} {S}] (\\ _ #headList))]')
for n,s in Q.items(): (H/f'{n}.src').write_text(s+'\n')
