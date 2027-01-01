# the opener is itself a case branch: (case LIST v) opens LIST's head; [v o unit] opens o
import itertools,os
exec(open('candidates/c3/x-f4d10f/blind-pay/varx.py').read().split('def loop')[0])
D='candidates/c3/x-f4d10f/blind-pay/z/'; os.makedirs(D,exist_ok=True)
V='(\\ h _ (case [#unConstrData h] (\\ _ f f)))'
for lv,a,b,o,kk in itertools.product(LE,SK,SK,['le','lt'],['','k']):
    B,E=('false','(case t [g g]) unit') if o=='le' else ('true','unit (case t [g g])')
    G=f'(\\ g o t (case (case [v o unit] (\\ a w (case [#equalsData a s] {B} {le(LE[lv],o)}))) {E}))'
    s=f"""(\\ c (let (v {V}) (case [#unConstrData c] (\\ _ f
 (case (case (case [#tailList (case {SK[a].replace('X','f')} v)] v) v) (\\ s p
 (case {SK[b].replace('X','(case f v)')} (\\ outs t
 (case [#tailList [#unMapData [#headList [#dropList 6 t]]]] error (let (g {G}) (case [#unListData outs] [g g])))))))))))"""
    if kk: s=s.replace('#tailList','k').replace('(let (v','(let (k #tailList v',1)
    open(f'{D}{lv}-{a}-{b}-{o}{kk}.src','w').write(s)
