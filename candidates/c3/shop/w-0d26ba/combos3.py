"""combos3.py: d layout x three ways to run the loop x where the redeemers are read x where leftover empty lists are swallowed"""
import itertools; from combos import price
P='[#unIData [#headList rest]]'; V='[#lookupCoin $ $ [#unValueData [#headList val]]]'; EQ='[#equalsData addr seller]'
T8='[#tailList [#unMapData [#headList [#dropList 8 t]]]]'
def lam(n,b): return '(\\ '+'_ '*n+b+')' if n else b
def build(A,B,D,loop,late):
    nil=2+(B=='tail')
    if late>nil: return None
    O='[#unListData outs]' if D in('passed','named') else '[#unListData (case t (\\ _ #headList))]'
    hit={'passed':'[#dropList 6]','named':'[#dropList 6]','outer':'unit','hit':f'(case {T8} error unit)'}[D]
    if D=='passed' and late: return None       # the outputs come after the empty lists
    hit=lam(late,hit)
    miss='[(case r s) s]' if loop=='v' else '(case r [s s])'
    test=f'(case (case {EQ} true [#lessThanInteger {V} {P}]) {hit} {miss})' if A=='lt' else f'(case (case {EQ} false [#lessThanEqualsInteger {P} {V}]) {miss} {hit})'
    if loop=='v': st=f'[(case {O} s) s]'; f=f'[o (\\ addr val r s {test})]'
    else: st=f'(case {O} [s s])'; f=f'(\\ s [o (\\ addr val r {test})])'
    pre='_ '*(nil-late)+('outs' if D=='passed' else '')
    wrap=lambda b: f'(\\ {pre} {b})' if pre.strip() else b
    if loop=='w': body=wrap(f'(case {O} [(\\ s [s s]) {f}])')
    else: body=f'[(\\ s {wrap(st)}) {f}]'
    ch=f'[o [o [o (\\ seller rest {body})]]]'
    w=f'(case [#tailList ri] {ch})' if B=='tail' else f'[{ch} (case ri (\\ _ #headList))]'
    if D=='named': w=f'(\\ outs {w})'
    if D in('passed','named'): w=f'(case [#tailList [#unMapData [#headList (case [#tailList t] {w})]]] error unit)'
    if D=='outer': w=f'(case {T8} error {w})'
    return f'[(\\ o [o [o (\\ _ t ri {w})]]) (\\ k x (case (case [#unConstrData x] #dropList) k))]'
def rows():
    L=[]
    for x in itertools.product(('lt','le'),('tail','head'),('passed','named','outer','hit'),('u','v','w'),(0,1,2,3)):
        s=build(*x)
        if s: L.append((*price(s),x,s))
    L.sort(key=lambda z:(z[0] is None,z[0],z[2])); return L
if __name__=='__main__':
    L=rows(); print(len(L))
    for i,z in enumerate(L[:14]):
        print(*z[:5]); 
        if i<4: open(f'g{i}.src','w').write(z[5]+'\n')
