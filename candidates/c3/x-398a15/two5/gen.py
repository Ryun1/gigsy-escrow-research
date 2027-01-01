"""gen.py: writes the programs of this folder. K keys, S signers, T the test on Data."""
from pathlib import Path
H=Path(__file__).resolve().parent
K='[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]'
S='[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]'
T='[#equalsData x y]'; W='(\\ _ unit)'
top=lambda b:f'(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r {b})))'
let=lambda n,v,b:f'[(\\ {n} {b}) {v}]'
def lay(k,s,t=T):
    L=f'[(case {k} h) h]'
    p1=f'(\\ h _ l (case l {L}))'
    go=lambda B,p=p1,m=None:top(let('p',p,f'[{W} '+(m or '[p {B} unit '+s+' unit]').replace('{B}',B)+']'))
    q=lambda hit,miss='[q y]':f'(\\ x n h y [(\\ q (case {t} {miss} {hit})) [(case n h p) h]])'
    PK='[q [#headList m] m]'
    P={}
    P['UNSAFE-asc-p']=go(q('(\\ m _ (case m q))'))
    P['peek-p']=go(q(f'(\\ m _ {PK})'))
    P['peek-case']=go(q('(\\ m _ (case m (\\ a _ [q a m])))'))
    P['constr']=go(q('(\\ m _ (case m (\\ a r [q a (constr 0 a r)])))'))
    P['inline']=go(f'(\\ x n h y (case {t} [(case n h p) h y] (\\ m _ [(case n h p) h [#headList m] m])))')
    P['pick']=go(f'(\\ x n h y [(case {t} (\\ q [q y]) (\\ q m _ {PK})) [(case n h p) h]])')
    P['same-key']=go(f'(\\ x n h y (case {t} [(case n h p) h y] (\\ m _ [h x n h [#headList m] m])))')
    P['late-y']=go(f'(\\ x n h m y [(\\ q (case {t} [q y] (\\ _ [q [#headList m]]))) [(case n h p) h m]])',f'(\\ h l _ (case l (\\ y m [(case {k} h) h m y])))','[p {B} '+s+' unit unit]')
    th=t.replace(' y',' [#headList y]')
    P['cells']=go(f'(\\ x n h y [(\\ q (case {th} [q y] (\\ m _ [q m m]))) [(case n h p) h]])',f'(\\ h _ l (case l (\\ _ [(case {k} h) h l])))')
    P['two-lists']=go(q('(\\ m _ _ [(case m q) m])'),f'(\\ h _ l a [(case a {L}) l])','[(\\ s [p {B} unit s s unit]) '+s+']')
    P['UNSAFE-endless']=go(q('(\\ m _ (case m q))').replace('(case n h p)','(case n h p)'),f'(\\ h {L})',f'(case {s} [p {{B}}] unit)').replace(f'(case {s} [p',f'[(case {s} [p').replace('] unit)]','] ) unit]]')
    # what the end of the keys does is a parameter from outside the body: C(e) walks all keys, then e
    C=f'(\\ e [(\\ h (case {k} [h h])) (\\ h x n y [(\\ q (case {t} [q y] (\\ m _ (case m q)))) (case n [h h] e)])])'
    P['twice-env']=top(let('C',C,f'[{W} [(\\ a [a a unit {s} unit]) (\\ a _ m (case m [C (\\ y [C [a a] y])]))]]'))
    # the same handed on from key to key
    P['twice-arg']=top(let('g',f'(\\ h e [(case {k} h) h e])',let('A','(\\ h a _ l (case l [g h (\\ h _ [g h a])]))',f'[{W} [A (\\ x n h e y [(\\ q (case {t} [q y] (\\ m _ (case m q)))) [(case n h e) h e]]) A unit {s} unit]]')))
    # a number behind the search says which phase it is
    P['phase']=top(let('p',f'(\\ h y l u [(\\ g (case u [(case l g) 0] [g y l 2] [(case l g) 2])) {L}])',f'[p (\\ x n h y [(\\ q (case {t} [q y] (\\ m u (case u [(case m q) 1] unit unit)))) [(case n h p) h]]) unit {s} 0]'))
    # hit at the first key: only the keys after it are left; hit elsewhere: all keys
    P['first']=top(let('p',f'(\\ h _ _ l (case l [(case {k} h) h true]))',f'[{W} [p (\\ x n h f y [(\\ q (case {t} [q y] (\\ m _ (case m (case f [(case {k} h) h true] q))))) [(case n h p) h false]]) unit unit {s} unit]]'))
    # second search with the lists swapped, keys going round for ever
    P['swap']=top(let('k',k,let('p','(\\ p i z h _ r (case r [(case i h) i z h] [p p i z h unit z]))',f'[{W} [p p k nil (\\ x n i z h y (case {t} [(case n h [p p]) i z h y] (\\ m _ [p p m k h y n]))) unit {s} unit]]')))
    P['swap2']=top(let('k',k,let('p','(\\ p i z h _ r (case r [(case i h) i z h] [p p i z h unit z]))',f'[{W} [p p k nil (\\ x n i z h y (case {t} [(case n h [p p]) i z h y] (\\ m _ [p p n [#tailList k] h y m]))) unit {s} unit]]')))
    del P['swap2']
    # the keys that are left are the state
    P['shrink']=top(let('R',f'(\\ g k y (case k (\\ x n (case {t} [#mkCons x [g g n y]] n)) k))',let('f','(\\ f k s (case s (\\ y m [f f [R R k y] m]) (case k (\\ _ t (case t error unit)) unit)))',f'[f f {k} {s}]')))
    # on failure the whole search again, hits then going to all keys
    P['again']=top(let('p',f'(\\ p h f _ l (case l [(case {k} h) h f] [p p h (\\ _ h [(case {k} h) h (\\ _ _ error)]) unit {s} unit]))',f'[{W} [p p (\\ x n h f y [(\\ q (case {t} [q y] (\\ m _ (case m [f q h])))) [(case n h [p p]) h f]]) (\\ q _ q) unit {s} unit]]'))
    return P
if __name__=='__main__':
    for n,s in lay(K,S).items(): (H/f'{n}.src').write_text(s+'\n')
    for n,s in lay(S,K).items():
        if n in('UNSAFE-asc-p','peek-p','first'): (H/f'{n.replace("asc","ko")if"asc" in n else "ko-"+n}.src').write_text(s+'\n')
