import itertools
D='candidates/c3/x-f4d10f/blind-pay/w/'
U='(\\ l (case [#unConstrData [#headList l]] (\\ _ f f)))'
SK={'tt':'[#tailList [#tailList X]]','dr':'[#dropList 2 X]'}
DS={ # how the four datum fields are reached: wrapper around the rest, policy, name, amount
 'cc':('(case p (\\ p q (case q (\\ n m HOLE))))','[#unBData p]','[#unBData n]','[#unIData [#headList m]]'),
 'ch':('(case p (\\ p q HOLE))','[#unBData p]','[#unBData [#headList q]]','[#unIData [#headList [#tailList q]]]'),
 'hh':('HOLE','[#unBData [#headList p]]','[#unBData [#headList [#tailList p]]]','[#unIData [#headList [#tailList [#tailList p]]]]'),
}
def loop(k,p,n,m):
    N=f'[#lookupCoin {p} {n} [#unValueData [#headList w]]]'
    if k=='list': return f'[(\\ g [g g [#unListData outs]]) (\\ g l (case [#lessThanEqualsInteger {m} (case [u l] (\\ a w (case [#equalsData a s] z {N})))] [g g [#tailList l]] unit))]'
    if k=='ot': return f'(let (g (\\ g o t (case [#lessThanEqualsInteger {m} (case [#unConstrData o] (\\ z f (case f (\\ a w (case [#equalsData a s] z {N})))))] (case t [g g]) unit))) (case [#unListData outs] [g g]))'
for a,b,d,k in itertools.product(SK,SK,DS,['list','ot']):
    w,p,n,m=DS[d]
    body=f"""(case {SK[b].replace('X','[u f]')} (\\ outs t
 (case [#tailList [#unMapData [#headList [#dropList 6 t]]]] error {loop(k,p,n,m)})))"""
    s=f"""(\\ c (let (u {U}) (case [#unConstrData c] (\\ z f
 (case [u [u [#tailList [u {SK[a].replace('X','f')}]]]] (\\ s p
 {w.replace('HOLE',body)}))))))"""
    open(f'{D}{a}-{b}-{d}-{k}.src','w').write(s)
