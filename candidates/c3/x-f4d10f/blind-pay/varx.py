# eq and le nested inside each other through `false`, for both contracts
import itertools
D='candidates/c3/x-f4d10f/blind-pay/x/'
U='(\\ l (case [#unConstrData [#headList l]] (\\ _ f f)))'
SK={'tt':'[#tailList [#tailList X]]','dr':'[#dropList 2 X]'}
LE={'shop':'LEQ<[#unIData [#headList p]]|[#lookupCoin $ $ [#unValueData [#headList w]]]>',
    'swap':'(case p (\\ p q (case q (\\ n m LEQ<[#unIData [#headList m]]|[#lookupCoin [#unBData p] [#unBData n] [#unValueData [#headList w]]]>))))'}
def le(s,o):
    i=s.index('LEQ<'); j=s.index('>',i); P,N=s[i+4:j].split('|')
    return s[:i]+(f'[#lessThanEqualsInteger {P} {N}]' if o=='le' else f'[#lessThanInteger {N} {P}]')+s[j+1:]
def loop(k,L,o):
    B,E=('false','NEXT unit') if o=='le' else ('true','unit NEXT')
    T=f'(\\ a w (case [#equalsData a s] {B} {L}))'
    if k=='list': return f'[(\\ g [g g [#unListData outs]]) (\\ g l (case (case [u l] {T}) {E.replace("NEXT","[g g [#tailList l]]")}))]'
    return f'(let (g (\\ g o t (case (case [#unConstrData o] (\\ _ f (case f {T}))) {E.replace("NEXT","(case t [g g])")}))) (case [#unListData outs] [g g]))'
for lv,a,b,k,o in itertools.product(LE,SK,SK,['list','ot'],['le','lt']):
    s=f"""(\\ c (let (u {U}) (case [#unConstrData c] (\\ _ f
 (case [u [u [#tailList [u {SK[a].replace('X','f')}]]]] (\\ s p
 (case {SK[b].replace('X','[u f]')} (\\ outs t
 (case [#tailList [#unMapData [#headList [#dropList 6 t]]]] error {loop(k,le(LE[lv],o),o)})))))))))"""
    open(f'{D}{lv}-{a}-{b}-{k}-{o}.src','w').write(s)
