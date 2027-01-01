"""gen.py: writes every program of this folder (NAME__variant.src). Layout parts are Python strings."""
from pathlib import Path
D=Path(__file__).parent; out={}
def w(n,s): out[n]=s; (D/f'{n}.src').write_text(s.strip()+"\n")
# ---------- two-of-three ----------
SIGS='[#unListData sg]'
KEYS='[#unListData (case [#unConstrData [#headList (case [#unConstrData (case ri (\\ _ #headList))] #dropList)]] (\\ _ #headList))]'
def tt(main,data=False):
    return f'(\\ c (case (case [#unConstrData c] (\\ _ q q)) (\\ tx ri (case (case [#unConstrData tx] (\\ _ [#dropList 8])) (\\ sg _ {main})))))'.replace('(\\ _ q q)','(\\ _ q q)')
def eq(k='k',x='x'): return f'[#equalsByteString [#unBData {k}] [#unBData {x}]]'
START=lambda body:f'[(\\ g [(case {SIGS} g) g]) {body}]'
# control: the known best
w('two__k', tt(f'[(\\ f [(\\ _ unit) [(case [(case {KEYS} f) f] f) f]]) (\\ k kr f {START(f"(\\ x sr g (case {eq()} [(case sr g (case kr f)) g] kr))")})]'))
# 1 annihilation (Tromp tuple numerals: a hit is [c n], a miss is [n c]); n = the rest of the keys as a function of c
C='(\\ n [n (\\ _ unit)])'
w('two__annih', tt(f'[(\\ h [(case {KEYS} h) h {C}]) (\\ k kr h c [(\\ n {START(f"(\\ x sr g (case {eq()} [(case sr g [n c]) g] [c n]))")}) [(case kr h (\\ _ unit)) h]])]').replace('(case sr g [n c]) g]','(case sr g (\\ _ [n c])) g]'))
# 1b the two functions stay on the stack; the end of the signers is the identity, a hit is the swap
w('two__annih-stack', tt(f'[(\\ h [(case {KEYS} h) h {C}]) (\\ k kr h c [{START(f"(\\ x sr g (case {eq()} [(case sr g (\\ _ (\\ n n))) g] (\\ n c [c n])))")} [(case kr h (\\ _ unit)) h] c])]'))
# 1c there and back again: the rest of the keys is evaluated first or on return, c is not named
w('two__taba', tt(f'[(\\ h [(case {KEYS} h) h {C}]) (\\ k kr h [{START(f"(\\ x sr g (case {eq()} [(case sr g (\\ _ (\\ n n))) g] (\\ n c [c n])))")} [(case kr h (\\ _ unit)) h]])]'))
# 1d the same, a hit names only n
w('two__taba-n', tt(f'[(\\ h [(case {KEYS} h) h {C}]) (\\ k kr h {START(f"(\\ x sr g (case {eq()} [(case sr g (\\ _ [(case kr h (\\ _ unit)) h])) g] (\\ c [c [(case kr h (\\ _ unit)) h]])))")})]'))
# 2 handlers wait on the stack; a hit eats one, unit needs an empty stack
w('two__wait', tt(f'[(\\ f [(case {KEYS} [f f]) [f f] (\\ _ _ unit)]) (\\ f k kr {START(f"(\\ x sr g (case {eq()} [(case sr g (\\ _ (case kr [f f]))) g] (\\ q (case kr q unit))))")})]'))
# 2b the loop is bound as a value h = [f f]
w('two__wait-ff', tt(f'[(\\ f [(\\ h [(case {KEYS} h) h (\\ _ _ unit)]) [f f]]) (\\ f k kr {START(f"(\\ x sr g (case {eq()} [(case sr g (\\ _ (case kr [f f]))) g] (\\ q (case kr q unit))))")})]'))
# 3 staging: the walk of the signers is a value that waits for its key, and is itself the outer function
G=f'(\\ x sr g k (case {eq()} [(case sr g (\\ _ _ kr f [(case kr f) f])) g k] (\\ kr _ kr)))'
w('two__staged', tt(f'[(\\ r [(\\ _ unit) [(case [(case {KEYS} r) r] r) r]]) {START(G)}]'))
# 3b j shared between the end and the main
G2=f'(\\ x sr g k (case {eq()} [(case sr g (\\ _ _ j)) g k] (\\ kr _ kr)))'
w('two__staged-j', tt(f'[(\\ j [(\\ r [(\\ _ unit) [j [j {KEYS} r] r]]) {START(G2)}]) (\\ l r [(case l r) r])]'))
# 3c the key and its rest as one waiting list, first compare on the opened head
G3=f'(\\ x sr g k (case {eq()} [(case sr g (\\ _ _ (\\ kr f (case kr [f f])))) g k] (\\ kr _ kr)))'
w('two__staged-ff', tt(f'[(\\ r [(\\ _ unit) [(case [(case {KEYS} r) r] r) r]]) {START(G)}]').replace('[(case kr f) f])) g k]','(case kr f f))) g k]') )
# ---------- shop ----------
O='(\\ k x (case (case [#unConstrData x] #dropList) k))'
OUTS='[#unListData (case t (\\ _ #headList))]'
PICK='(case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList))'
def shopT(v='v'): return f'(case [#equalsData a m] false [#lessThanEqualsInteger [#unIData [#headList rest]] [#lookupCoin $ $ [#unValueData (case {v} {PICK})]]])'
def swapT(v='v'): return f'(case [#equalsData a m] false (case rest (\\ p g [#lessThanEqualsInteger [#unIData (case g (\\ _ #headList))] [#lookupCoin [#unBData p] [#unBData [#headList g]] [#unValueData (case {v} {PICK})]]])))'
def pay(loop,o=O): return f'[(\\ o [o [o (\\ _ t i (case [#tailList i] [o [o [o (\\ m rest _ _ _ {loop})]]]))]]) {o}]'
Q='(\\ k l (case l (\\ x [k (case [#unConstrData x] #dropList)])))'
for N,T in (('shop',shopT),('swap',swapT)):
    # control
    w(f'{N}__k', pay(f'[(\\ s [(case {OUTS} s) s]) [o (\\ a v r s (case {T()} [(case r s) s] unit))]]'))
    # 4 zipper opener: takes a list, gives the fields of its first record and the rest of the list; a miss is [s r s]
    w(f'{N}__cell', f'[(\\ q (\\ c [q (\\ f i (case f (\\ _ t [q [q [q (\\ d _ _ _ (case d (\\ m rest [(\\ s [s {OUTS} s]) [q (\\ fs r s (case fs (\\ a v (case {T()} [s r s] unit))))]])))]] [#tailList i]]))) (case [#unConstrData c] #dropList)])) {Q}]')
    # 5 annihilation: both answers wait as arguments, the test picks who eats whom: a miss is (\_ rest), a hit drops the lot
    w(f'{N}__stack', pay(f'[(\\ s [(case {OUTS} s) s]) [o (\\ a v (case {T()} (\\ r s [(case r s) s]) (\\ _ _ unit)))]]'))
    # 6 there and back again: the walk finds the address and returns its value and the rest; the amount is tested by the caller, who walks on
    amt=T().replace('(case [#equalsData a m] false ','',1)[:-1]
    w(f'{N}__gen', pay(f'[(\\ s [(case {OUTS} s) s]) [o (\\ a (case [#equalsData a m] (\\ _ r s [(case r s) s]) (\\ v r s (case {amt} [(case r s) s] unit))))]]'))
    # 6b the same with the way on written once, as a function that waits on the stack
    w(f'{N}__gen-n', pay(f'[(\\ n [(\\ s [(case {OUTS} s) s]) [o (\\ a (case [#equalsData a m] (\\ _ n) (\\ v (case {amt} n (\\ _ _ unit)))))]]) (\\ r s [(case r s) s])]'))
    # 7 polyvariadic tie: the opener hands on itself first, so its own k is the loop (self application only in the loop)
    w(f'{N}__tie', f'[(\\ o [o [o (\\ _ t i (case [#tailList i] [o [o [o (\\ m rest _ _ _ (case {OUTS} [(\\ p [p p]) (\\ p [o (\\ a v (case {T()} [#chooseUnit unit] (\\ _ unit)))])]))]]]))]]) {O}]'.replace('(case '+T()+' [#chooseUnit unit] (\\ _ unit))',f'(\\ r (case {T()} (case r [p p]) unit))'))
if __name__=='__main__': print(len(out),'files')
