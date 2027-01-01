"""gen.py: writes the programs of this folder, on Data (-d) and on bytes. K keys, S signers, T the test (x a key, y a signer)."""
from pathlib import Path
H=Path(__file__).resolve().parent
OPT='[#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]'
K=f'[#unListData (case [#unConstrData {OPT}] (\\ _ #headList))]'
S='[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]'
top=lambda b:f'(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r {b})))'
def let(*a):
    *p,b=a
    for n,v in reversed(list(zip(p[::2],p[1::2]))): b=f'[(\\ {n} {b}) {v}]'
    return b
abc=lambda b:f'(case {K} (\\ a r (case r (\\ b r (case r (\\ d _ {b}))))))'
def lay(T):
    P={}; pk=f'(\\ s (case {K} [s s]))'; ps=f'(\\ s (case {S} [s s]))'; t=T('x','y')
    rec='(case m [p s] true)'
    # answers combined on the way back: true, no hit; false, one; unit, two or three. Nothing but unit opens.
    P['UNSAFE-back']=top(let('p',pk,f'(case {S} [p (\\ s x n y (case {t} [(case n [s s] (\\ _ m {rec})) y] (\\ m (case {rec} unit false))))])'))
    # the same, the keys' list named
    kk='(\\ s (case k [s s]))'
    P['UNSAFE-back-k']=top(let('k',K,'p',kk,f'(case {S} [p (\\ s x n y (case {t} [(case n [s s] (\\ _ m {rec})) y] (\\ m (case {rec} unit false))))])'))
    # the same, one outer step; the inner search answers with what is done to the later signers' answer
    I='(\\ v v)'; F='(\\ v (case v unit false))'
    P['UNSAFE-back-o']=top(f'[(\\ o (case {S} [o o])) (\\ o y m [[(\\ g (case {K} [g g])) (\\ s x n (case {t} (case n [s s] {I}) {F}))] (case m [o o] true)])]')
    # the way back over the keys: unit, nobody missing; a function, one; a second miss is a case on a function and fails
    rk='(case n [p s] unit)'
    b=f'(\\ s y m x (case {t} [(case m [s s] (\\ _ n (case {rk} (\\ _ unit)))) x] (\\ n {rk})))'
    P['miss-back']=top(let('p',ps,f'[(\\ _ unit) (case {K} [p {b}])]'))
    P['miss-back-s']=top(let('l',S,'p','(\\ s (case l [s s]))',f'[(\\ _ unit) (case {K} [p {b}])]'))
    # the count is the context's own list r (two elements): a hit drops one, dropping from [] is harmless, [] at the end opens
    inn=lambda l,miss,hit,a:f'[(\\ g (case {l} [g g])) (\\ s {a} (case {t} (case {a[-1]} [s s] {miss}) {hit}))]'
    P['back-r']=top(f"(case [(\\ o (case {S} [o o])) (\\ o y m [{inn(K,I,'[#dropList 1]','x n')} (case m [o o] r)])] error unit)")
    P['back-r-k']=top(let('k',K,f"(case [(\\ o (case {S} [o o])) (\\ o y m [{inn('k',I,'[#dropList 1]','x n')} (case m [o o] r)])] error unit)"))
    # over the keys: every missing key takes one off r, one must be left; a third miss fails by itself
    P['miss-tail']=top(f"(case [(\\ o (case {K} [o o])) (\\ o x n [{inn(S,'#tailList',I,'y m')} (case n [o o] r)])] (\\ _ _ unit))")
    P['miss-tail-l']=top(let('l',S,f"(case [(\\ o (case {K} [o o])) (\\ o x n [{inn('l','#tailList',I,'y m')} (case n [o o] r)])] (\\ _ _ unit))"))
    return P
if __name__=='__main__':
    D=lay(lambda x,y:f'[#equalsData {x} {y}]'); B=lay(lambda x,y:f'[#equalsByteString [#unBData {x}] [#unBData {y}]]')
    for n,s in D.items(): (H/f'{n}-d.src').write_text(s+'\n')
    for n,s in B.items(): (H/f'{n}.src').write_text(s+'\n')
    X={}
    # one walk for both lists: p is what is asked of an element, u what a hit does with the rest
    W='(\\ p u [(\\ g [g g]) (\\ s x (case [p x] (\\ r (case r [s s] false)) u))])'
    q=f'(\\ y (case {K} [w [#equalsData y] (\\ _ true)]))'
    X['one-walk-d']=top(let('w',W,'o',f'[w {q}]',f'(case {S} [o (\\ r (case r [o (\\ _ unit)]))])'))
    X['one-walk-k-d']=top(let('k',K,'w',W,'o',f'[w {q.replace(K,"k")}]',f'(case {S} [o (\\ r (case r [o (\\ _ unit)]))])'))
    # keys as three arguments that turn at the end of the signers; a hit puts a copy of another key in its place
    st='(case l [s s])'
    L=lambda t:f'(\\ s y m a b d (case {t} [(case m [s s] (\\ a b d [{st} b d a])) a b d] (\\ t [t {st} b d b])))'
    for n,t in(('turn-d','[#equalsData a y]'),('turn','[#equalsByteString [#unBData a] [#unBData y]]')):
        X[n]=top(abc(let('l',S,f'[(\\ s {st}) {L(t)} a b d (\\ q q) (\\ _ _ _ _ unit)]')))
    # the same, only the key in turn is named, the other two wait on the stack
    L2='(\\ s y m a (case [#equalsData a y] [(case m [s s] (\\ a b d [%s b d a])) a] (\\ b d t [t %s b d b])))'%(st,st)
    X['turn2-d']=top(abc(let('l',S,f'[(\\ s {st}) {L2} a b d (\\ q q) (\\ _ _ _ _ unit)]')))
    # one fold for both lists: the inner answer is what is done to r, as in miss-tail
    FO='(\\ f z [(\\ g [g g]) (\\ s x r [f x (case r [s s] z)])])'
    X['one-fold-d']=top(let('w',FO,f'(case (case {K} [w (\\ x v [(case {S} [w (\\ y v (case [#equalsData x y] v (\\ v v))) #tailList]) v]) r]) (\\ _ _ unit))'))
    # one signer against three keys written out, the walk fails at the end by itself
    Z='(\\ s y r [(\\ e (case [e a] (case [e b] (case [e d] (case r [s s]) r) r) r)) [#equalsData y]])'
    X['in3-d']=top(abc(let('o',f'[(\\ g [g g]) {Z}]',f'[(\\ _ unit) (case (case {S} o) o)]')))
    for n,s in X.items(): (H/f'{n}.src').write_text(s+'\n')
