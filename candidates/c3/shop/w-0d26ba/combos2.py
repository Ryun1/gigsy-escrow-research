"""combos2.py: the layout where the redeemers check stands alone and a hit is the unit; equal-sized choices priced together"""
import itertools; from combos import price
P='[#unIData [#headList rest]]'; V='[#lookupCoin $ $ [#unValueData [#headList val]]]'; EQ='[#equalsData addr seller]'
T='[#tailList [#unMapData [#headList [#dropList 8 t]]]]'; O='[#unListData (case t (\\ _ #headList))]'
def build(A,B,where,late,form):
    nil=2+(B=='tail'); 
    if late>nil: return None
    k=late+(form=='l'); hit='unit' if where=='outer' else f'(case {T} error unit)'
    if k: hit='(\\ '+'_ '*k+hit+')'
    miss='[s s]' if form=='l' else '(case r [s s])'
    test=f'(case (case {EQ} true [#lessThanInteger {V} {P}]) {hit} {miss})' if A=='lt' else f'(case (case {EQ} false [#lessThanEqualsInteger {P} {V}]) {miss} {hit})'
    f=f'(\\ s l (case l [o (\\ addr val {test})]))' if form=='l' else f'(\\ s [o (\\ addr val r {test})])'
    st=f'[s s {O}]' if form=='l' else f'(case {O} [s s])'
    if nil>late: st='(\\ '+'_ '*(nil-late)+st+')'
    ch=f'[o [o [o (\\ seller rest [(\\ s {st}) {f}])]]]'
    w=f'(case [#tailList ri] {ch})' if B=='tail' else f'[{ch} (case ri (\\ _ #headList))]'
    if where=='outer': w=f'(case {T} error {w})'
    return f'[(\\ o [o [o (\\ _ t ri {w})]]) (\\ k x (case (case [#unConstrData x] #dropList) k))]'
L=[]
for x in itertools.product(('lt','le'),('tail','head'),('outer','hit'),(0,1,2,3),('r','l')):
    s=build(*x)
    if s: L.append((*price(s),x,s))
L.sort(key=lambda z:(z[0] is None,z[0],z[2]))
for i,z in enumerate(L):
    if i<16: print(*z[:5])
    if i<3: open(f'v/split{i}.src','w').write(z[5]+'\n')
