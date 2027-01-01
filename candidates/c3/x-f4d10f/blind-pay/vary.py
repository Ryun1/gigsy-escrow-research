# opener takes a Data (not a list)
import itertools
exec(open('candidates/c3/x-f4d10f/blind-pay/varx.py').read().split('def loop')[0])
D='candidates/c3/x-f4d10f/blind-pay/y/'
os=__import__('os'); os.makedirs(D,exist_ok=True)
U={'u':'(\\ x (case [#unConstrData x] (\\ _ f f)))'}
R={'t':'[#headList [#tailList r]]','c':None}
for lv,b,o,st in itertools.product(LE,SK,['le','lt'],['let','app']):
    B,E=('false','(case t [g g]) unit') if o=='le' else ('true','unit (case t [g g])')
    G=f'(\\ g o t (case (case [u o] (\\ a w (case [#equalsData a s] {B} {le(LE[lv],o)}))) {E}))'
    X='[#unListData outs]'
    lp=f'(let (g {G}) (case {X} [g g]))' if st=='let' else f'(case {X} [(\\ g [g g]) {G}])'
    s=f"""(\\ c (let (u {U['u']}) (case [u c] (\\ tx r
 (case [u [#headList [u [#headList [#tailList [u [#headList [#tailList r]]]]]]]] (\\ s p
 (case {SK[b].replace('X','[u tx]')} (\\ outs t
 (case [#tailList [#unMapData [#headList [#dropList 6 t]]]] error {lp})))))))))"""
    open(f'{D}{lv}-{b}-{o}-{st}.src','w').write(s)
