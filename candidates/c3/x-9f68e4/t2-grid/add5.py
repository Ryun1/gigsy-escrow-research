import gen; from gen import *
from add3 import VX
L.clear()
OPT='(case [#unConstrData (case r (\\ _ #headList))] #dropList)'
O=lambda t:CT(f'(case {OPT} (\\ o _ {t}))')
KO='[#unListData (case [#unConstrData o] (\\ _ #headList))]'
def body(inner): return f'[(\\ p [(\\ g [{WR} (case (case {S} g) g)]) [p {VX}]]) (\\ h (case {inner} [h h]))]'
L['po']=O(body(KO))
L['pl']=CT(f'[(\\ l {body("l")}) {K}]')
KC='(case [#unConstrData [#headList %s]] #dropList)'%OPT   # the datum's fields: one cell, the closed list
L['pd']=CT(f'(case {KC} (\\ d _ {body("[#unListData d]")}))')
if __name__=='__main__':
    for n,p in L.items():
        for s,e in (('',B),('d',D)): (W/f'{n}{s}.src').write_text(p.replace('EQ',e)+'\n')
