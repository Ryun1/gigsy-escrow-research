"""combos4.py: the redeemers check wraps the info list, or the outputs, so its last bit falls before the empty strings"""
import itertools; from combos import price
P='[#unIData [#headList rest]]'; V='[#lookupCoin $ $ [#unValueData [#headList val]]]'; EQ='[#equalsData addr seller]'
T='[#tailList [#unMapData [#headList [#dropList 8 t]]]]'; O0='[#unListData (case t (\\ _ #headList))]'
lam=lambda n,b: '(\\ '+'_ '*n+b+')' if n else b
def build(A,B,where,loop,late):
    nil=2+(B=='tail')
    if late>nil: return None
    chk=lambda x: f'(case {T} error {x})'
    O='[#unListData '+chk('(case t (\\ _ #headList))')+']' if where=='data' else chk(O0) if where=='outs' else O0
    miss='[(case r s) s]' if loop=='v' else '(case r [s s])'; hit=lam(late,'unit')
    test=f'(case (case {EQ} true [#lessThanInteger {V} {P}]) {hit} {miss})' if A=='lt' else f'(case (case {EQ} false [#lessThanEqualsInteger {P} {V}]) {miss} {hit})'
    if loop=='v': body=f'[(\\ s {lam(nil-late,f"[(case {O} s) s]")}) [o (\\ addr val r s {test})]]'
    elif loop=='u': body=f'[(\\ s {lam(nil-late,f"(case {O} [s s])")}) (\\ s [o (\\ addr val r {test})])]'
    else: body=lam(nil-late,f'(case {O} [(\\ s [s s]) (\\ s [o (\\ addr val r {test})])])')
    ch=f'[o [o [o (\\ seller rest {body})]]]'
    if B=='tail': i='[#tailList ri]'; w=f'(case {chk(i) if where=="info" else i} {ch})'
    else:
        i='(case ri (\\ _ #headList))'; w=f'[{ch} {chk(i) if where=="info" else i}]'
        if where=='ri': w=f'[{ch} (case {chk("ri")} (\\ _ #headList))]'
    return f'[(\\ o [o [o (\\ _ t ri {w})]]) (\\ k x (case (case [#unConstrData x] #dropList) k))]'
L=[]
for x in itertools.product(('lt','le'),('tail','head'),('info','outs','data'),('u','v','w'),(0,1,2,3)):
    s=build(*x)
    if s: L.append((*price(s),x,s))
L.sort(key=lambda z:(z[0] is None,z[0],z[2])); print(len(L))
for i,z in enumerate(L[:10]):
    print(*z[:5])
    if i<3: open(f'h{i}.src','w').write(z[5]+'\n')
