"""Writes this folder's hand-made layouts (H12 single loops, H13 the knot j, own ideas). Suffix d: #equalsData instead of bytes. Names in LEAD say which exist only on Data."""
from pathlib import Path
W=Path(__file__).parent
B='[#equalsByteString [#unBData x] [#unBData y]]'; D='[#equalsData x y]'
K='[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]'
CT='(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r %s)))'
S8='(case (case [#unConstrData tx] (\\ _ [#dropList 8])) (\\ s _ %s))'
SO='[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]'
S='[#unListData s]'; WR='(\\ _ unit)'
A=lambda t:CT%(S8%t)            # keys' list used once as KK, signers' field closed in s
BK=lambda t:CT%f'[(\\ ks {t}) {K}]'   # signers outside: keys' list opened and named ks
L={}
L['k5']=A(f'[(\\ g [{WR} [(case [(case {K} g) g] g) g]]) (\\ x m z [(\\ h [(case {S} h) h]) (\\ y n h (case EQ [(case n h (case m z)) h] m))])]')
# --- H12, one recursion. G: the next outer element with the whole inner list again; also how it all begins
G=lambda inner:f'(\\ e _ l (case l [(case {inner} e) e]))'   # self is e: s is the signers' cell
L['o-share']=A(f'[(\\ G [(\\ f [{WR} [G f f [G f f {K}]]]) (\\ y n e x m (case EQ [(case n e G) e x m] m))]) {G(S)}]')
L['UNSAFE-o-sig']=BK(f'[(\\ G [(\\ f [{WR} [G f f [G f f {SO}]]]) (\\ x n s y m (case EQ [(case n s G) s y m] m))]) {G("ks")}]')
# the count is what follows a hit: k takes the rest of the keys; the last k ends in unit
L['o-wait']=A(f'[(\\ G [(\\ f [G f (\\ m [G f {WR} f m]) f {K}]) (\\ y n e k x m (case EQ [(case n e G) e k x m] [k m]))]) (\\ e k _ l (case l [(case {S} e) e k]))]')
# at most one miss: the end of the signers hands on to a function that has no second miss (F with G replaced by error-like s)
L['o-inl']=A(f'[(\\ f [{WR} (case (case {K} [(case {S} f) f]) [(case {S} f) f])]) (\\ y n e x m (case EQ [(case n e (\\ e _ l (case l [(case {S} e) e]))) e x m] m))]')
# x and m kept as the outer list l itself: no m, no x carried apart
L['o-list']=A(f'[(\\ G [(\\ f [{WR} [G f [G f {K}]]]) (\\ y n e l (case l (\\ x m (case EQ [(case n e (\\ _ _ [G e m])) e l] m))))]) (\\ e l [(case {S} e) e l])]')
# --- H13, j isn't applied to itself
J='(\\ l k [(case l k) k])'
L['j-plain']=A(f'[(\\ j [(\\ g [{WR} [j [j {K} g] g]]) (\\ x m z [j {S} (\\ y n h (case EQ [(case n h (case m z)) h] m))])]) {J}]')
# the end of a list is a call with something that equals no key (the context): then the inner miss, the inner end and the next key are all just j
JN='(\\ l k [(case l k (\\ k [k c])) k])'; W2='(case %s (\\ _ _ unit) unit)'
L['j-dummy']=A(f'[(\\ j [(\\ g {W2%("[j [j "+K+" g] g]")}) (\\ x [j {S} (\\ y (case EQ j (\\ _ _ r _ r)))])]) {JN}]')
L['UNSAFE-j-dummy-wrap']=A(f'[(\\ j [(\\ g [{WR} [j [j {K} g] g]]) (\\ x [j {S} (\\ y (case EQ j (\\ _ _ r _ r)))])]) {JN}]')
# no double start: what a hit does waits on the stack
L['j-stack']=A(f'[(\\ j [(\\ g [j {K} [g (\\ _ _ r _ [j r])] [g (\\ _ _ _ _ unit)]]) (\\ q x [j {S} (\\ y (case EQ j q))])]) {JN}]')
# signers outside, keys inside, keys' list named
L['UNSAFE-j-dummy-sig']=BK(f'[(\\ j [(\\ g {W2%("[j [j "+SO+" g] g]")}) (\\ y [j ks (\\ x (case EQ j (\\ _ _ r _ r)))])]) {JN}]')
# the end calls a function handed to j instead: j e l k; only the inner one has an end
L['j-end']=A(f'[(\\ j [(\\ g [{WR} [j [j {K} g unit] g unit]]) (\\ x [j {S} (\\ y (case EQ j (\\ _ _ _ r _ _ r))) (\\ _ _ j)])]) (\\ l k e [(case l k e) k e])]')
# the test inside the inner loop, which takes the whole list
L['h-test']=A(f'[(\\ g [{WR} [(case [(case {K} g) g] g) g]]) (\\ x m z [(\\ h [h {S} h]) (\\ l h (case l (\\ y n (case EQ [h n h] m)) [(case m z) z]))])]')
# the end of the inner list picks up the rest of the keys and the outer function, which wait on the stack; after a second miss the function in its place is an error behind a lambda
JX='(\\ l k [(case l k (\\ _ m g [(case m g) g])) k])'
L['j-next']=A(f'[(\\ j [(\\ g {W2%("[j [j "+K+" g] g]")}) (\\ x [j {S} (\\ y (case EQ j (\\ _ _ r _ r)))])]) {JX}]')
# j for the outer list only, already knowing g
L['j-once']=A(f'[(\\ g [(\\ t [{WR} [t [t {K}]]]) (\\ l [(case l g) g])]) (\\ x m z [(\\ h [(case {S} h) h]) (\\ y n h (case EQ [(case n h (case m z)) h] m))])]')
# --- own: majority as nested choices over the three keys by name, no loop over them. [q x a b]: a if x signed, else [b h]
Q=f'(\\ x m z [(\\ h [(case {S} h) h]) (\\ y n h (case EQ [(case n h z) h] m))])'
L['maj']=A(f'(case {K} (\\ a r (case r (\\ b r (case r (\\ d _ [(\\ q [q a [q b unit [q d unit]] (\\ _ [q b [q d unit unit] unit])]) {Q}]))))))')
# (b or d) by k5's own g with a unit for the rest of the keys: `case` on a unit just gives its branch, so a miss goes to z and a hit is unit. No wrapper
GK=f'(\\ x m z [(\\ h [(case {S} h) h]) (\\ y n h (case EQ [(case n h (case m z)) h] m))])'
L['maj-rest']=A(f'[(\\ g (case [(case {K} g) g] (\\ x r [g x unit (case r (\\ d _ [g d unit]) unit)]))) {GK}]')
# all on units: a, then b, then d; what a hit does is a function made on the spot, so nothing is tried too early
L['maj-lazy']=A(f'(case {K} (\\ a r (case r (\\ b r (case r (\\ d _ [(\\ q [(\\ t [q a [q b unit t] (\\ _ [q b [t t] unit])]) [q d unit]]) {Q}]))))))')
# of every two keys one has signed: three searches that can only fail, so the inner end needs nothing
P2=lambda e:f'(\\ p q [(\\ h (case {S} [h h])) (\\ h y n {e})])'
T1=P2('(case EQ1 (case EQ2 (case n [h h]) unit) unit)')
N3=lambda t:f'(case {K} (\\ a r (case r (\\ b r (case r (\\ d _ {t}))))))'
L['cnf']=A(N3(f'[(\\ P (case [P a b] (case [P a d] [P b d]))) {T1}]'))
# the same, every pair as (key, each later key): the outer list is walked and its rest unrolled
L['cnf-rest']=A(f'[(\\ P (case {K} (\\ a r [(\\ w (case [w a] (case r (\\ b r (case r (\\ d _ [P b d])))))) (\\ a (case r (\\ b r (case [P a b] (case r (\\ d _ [P a d]))))))]))) {T1}]')
# for every key left out, a signer that's one of the others: a list with that key replaced by the context (Data only) is not needed, the pair is enough: all pairs with the rest handed on
L['cnf-hand']=A(N3(f'[(\\ P [P a b [P a d [P b d unit]]]) (\\ p q u [(\\ h (case {S} [h h])) (\\ h y n (case EQ1 (case EQ2 (case n [h h]) u) u))])]'))
for k in L:
    if k[:3]=='cnf': L[k]=L[k].replace('EQ1','<EQ|p>').replace('EQ2','<EQ|q>')
import re
fix=lambda p,e:re.sub(r'<EQ\|(.)>',lambda m:e.replace(' x',' '+m[1]),p).replace('EQ',e)
for n,p in L.items():
    if '[k c]' not in p: (W/f'{n}.src').write_text(fix(p,B)+'\n')
    (W/f'{n}{"" if "[k c]" in p else "-d"}.src').write_text(fix(p,D)+'\n')
