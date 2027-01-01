"""e.py: the opener hands every continuation itself, so the loop has no binding of its own; equal-sized choices priced together"""
import itertools; from combos import price
P='[#unIData [#headList rest]]'; V='[#lookupCoin $ $ [#unValueData [#headList val]]]'; EQ='[#equalsData addr seller]'
def build(A,B,late):
    nil=2+(B=='tail')
    if late>nil: return None
    hit='[#dropList 6]'; miss='(case r [o self])'
    test=f'(case (case {EQ} true [#lessThanInteger {V} {P}]) {hit} {miss})' if A=='lt' else f'(case (case {EQ} false [#lessThanEqualsInteger {P} {V}]) {miss} {hit})'
    K=f'(\\ self addr val r {test})'
    st=f'(case [#unListData outs] [o {K}])'
    if B=='tail': W=f'(case [#tailList ri] [o (\\ _ [o (\\ _ [o (\\ _ seller rest _ _ _ outs {st})])])])'
    else: W=f'[o (\\ _ [o (\\ _ [o (\\ _ seller rest _ _ outs {st})])]) (case ri (\\ _ #headList))]'
    main=f'[o (\\ _ [o (\\ _ _ t ri (case [#tailList [#unMapData [#headList (case [#tailList t] {W})]]] error unit))])]'
    return f'[(\\ o {main}) (\\ k x (case (case [#unConstrData x] #dropList) [k k]))]'
if __name__=='__main__':
    for x in itertools.product(('lt','le'),('tail','head'),(0,)):
        s=build(*x); print(*price(s),x); open(f'v/e-{x[0]}-{x[1]}.src','w').write(s+'\n')
