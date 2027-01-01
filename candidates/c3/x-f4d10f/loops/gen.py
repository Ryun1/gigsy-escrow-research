# gen.py: writes the two-of-three variants from pieces
import os
W=os.path.dirname(os.path.abspath(__file__))
S='[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]'
SOME='[#unConstrData [#headList (case [#unConstrData (case rest (\\ _ #headList))] #dropList)]]'
KEYS=f'[#unListData (case {SOME} (\\ _ #headList))]'
def prog(body): return f'(\\ v1 (case (case [#unConstrData v1] #dropList) (\\ tx rest {body})))'
def inner(k,miss,hit): return f'[(\\ t (case {k} [t t])) (\\ t y ys (case [#equalsData x y] (case ys [t t] {miss}) {hit}))]'
V={}
V['t5']=prog(f'[(\\ keys [(\\ o [(\\ _ unit) [o o [o o {S}]]]) (\\ o l (case l (\\ x {inner("keys","[o o]","(\\ r r)")})))]) {KEYS}]')
V['t6']=prog(f'[(\\ keys [(\\ o [(\\ _ unit) (case (case {S} [o o]) [o o])]) (\\ o x xs {inner("keys","(case xs [o o])","xs")})]) {KEYS}]')
V['t7']=prog(f'[(\\ o [(\\ _ unit) [o o [o o {S}]]]) [(\\ keys o l (case l (\\ x {inner("keys","[o o]","(\\ r r)")}))) {KEYS}]]')
for n,s in V.items(): open(f'{W}/{n}.src','w').write(s+'\n')
