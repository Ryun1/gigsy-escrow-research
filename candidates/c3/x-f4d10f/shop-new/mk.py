import itertools
G='(case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList))'
O='(\\ k x (case (case [#unConstrData x] #dropList) k))'
outs='(case t (\\ _ #headList))'
def prog(guard, order, start, last):
    val = f'(case val {G})' if guard=='v' else '[#headList val]'
    pr  = f'(case rest {G})' if guard=='p' else '[#headList rest]'
    ut  = f'(case rest {G})' if guard=='x' else pr
    look= f'[#lookupCoin $ $ [#unValueData {val}]]'; p=f'[#unIData {pr}]'
    eq = '[#equalsData addr seller]' if order=='as' else '[#equalsData seller addr]'
    if last=='le': t=f'(case (case {eq} false [#lessThanEqualsInteger {p} {look}]) (case r [s s]) unit)'
    else: t=f'(case (case {eq} true [#lessThanInteger {look} {p}]) unit (case r [s s]))'
    if start=='let': b=f'[(\\ s (case [#unListData {outs}] [s s])) (\\ s [o (\\ addr val r {t})])]'
    else: b=f'(case [#unListData {outs}] [(\\ s [s s]) (\\ s [o (\\ addr val r {t})])])'
    return f'[(\\ o [o [o (\\ _ t i (case [#tailList i] [o [o [o (\\ seller rest _ _ _ {b})]]]))]]) {O}]'
for n,c in enumerate(itertools.product('vp',['as','sa'],['let','case'],['le','lt'])):
    open(f'candidates/c3/x-f4d10f/shop-new/g{n:02d}-{"-".join(c)}.src','w').write(prog(*c)+'\n')
