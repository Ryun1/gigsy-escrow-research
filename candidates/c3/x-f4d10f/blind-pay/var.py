# hand variants of shop-b, composed from pieces
import itertools
D='candidates/c3/x-f4d10f/blind-pay/v/'
import os; os.makedirs(D,exist_ok=True)
U={'cc':'(\\ l (case l (\\ h _ (case [#unConstrData h] (\\ _ f f)))))','snd':'(\\ l [#sndPair [#unConstrData [#headList l]]])','case':'(\\ l (case [#unConstrData [#headList l]] (\\ _ f f)))'}
SK={'tt':'[#tailList [#tailList X]]','dr':'[#dropList 2 X]'}
def loop(k):
    N='[#lookupCoin $ $ [#unValueData [#headList w]]]'
    P='[#unIData [#headList p]]'
    if k=='list': return f'[(\\ g [g g [#unListData outs]]) (\\ g l (case [#lessThanEqualsInteger {P} (case [u l] (\\ a w (case [#equalsData a s] z {N})))] [g g [#tailList l]] unit))]'
    if k=='ot': return f'(let (g (\\ g o t (case [#lessThanEqualsInteger {P} (case [#unConstrData o] (\\ z f (case f (\\ a w (case [#equalsData a s] z {N})))))] (case t [g g]) unit))) (case [#unListData outs] [g g]))'
    if k=='lcase': return f'(let (g (\\ g l (case l (\\ o t (case [#lessThanEqualsInteger {P} (case [#unConstrData o] (\\ z f (case f (\\ a w (case [#equalsData a s] z {N})))))] [g g t] unit))))) [g g [#unListData outs]])'
    if k=='eqin': return f'[(\\ g [g g [#unListData outs]]) (\\ g l (case (case [u l] (\\ a w [#equalsData s (case [#lessThanEqualsInteger {P} {N}] c a)])) [g g [#tailList l]] unit))]'
for u,a,b,k in itertools.product(U,SK,SK,['list','ot','lcase','eqin']):
    s=f"""(\\ c (let (u {U[u]}) (case [#unConstrData c] (\\ z f
 (case [u [u [#tailList [u {SK[a].replace('X','f')}]]]] (\\ s p
 (case {SK[b].replace('X','[u f]')} (\\ outs t
 (case [#tailList [#unMapData [#headList [#dropList 6 t]]]] error {loop(k)})))))))))"""
    open(f'{D}{u}-{a}-{b}-{k}.src','w').write(s)
