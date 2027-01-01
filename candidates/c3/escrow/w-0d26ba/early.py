"""early.py: the redeemer opened before the purpose and datum, with each known ending. Hand-picked spellings, no search."""
from pathlib import Path
S='(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))'
O='(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))'; H='(\\ _ #headList)'
VAL=f'[open {H} [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]'
OUT=f'(case txr {H})'; D='[#unIData [#headList dl]]'; SIG='(case g [search [#equalsData poster]])'
def pay(k,W,nd): return f'[search [#equalsData [#constrData {k} [#mkCons {W} [#mkCons {VAL} [#mkCons {nd} closed]]]]] {OUT}]'
def early(body,datum='nil'):
    k=f'(case opt [open [open (\\ poster dl {datum} _ (case [#dropList 6 txr] [open [open (\\ bnd closed _ g {body})]]))]])'
    return f'(let (search {S} open {O})\n[open [open (\\ ins txr cr (case cr (\\ red (case [#unConstrData red] (\\ tag fields more (case more [open (\\ own opt _ {k})]))))))]])'
W='[#headList fields]'; first=lambda x:f'(case [#unConstrData {x}] {H})'
keys=f'(case [#unConstrData c] #dropList)'
LE=lambda s:f'[#lessThanEqualsInteger [#unIData {s}] {D}]'
out={}
# a1's ending: the winner's keys compared by dropList, tag as the payment's; the empty rest of the fields is the closed datum's list
A=lambda tail:f'[open (\\ c _ ex (case [#equalsData poster [{pay("tag",W,"[#constrData tag ex]")} {keys}]] {tail}))]'
Rb=f'[open (\\ s _ (case {LE("s")} (\\ _ tag))) bnd]'
out['early-a1']=early(f'(case [(case fields {A("#tailList")} {Rb}) [#unMapData {SIG}]] error unit)','_')
# the refund never opens the map
out['early-lazy']=early(f'(case [(case fields {A("(\\ m [#tailList [#unMapData m]])")} {Rb}) {SIG}] error unit)','_')
# chooseList ending, bound read without the opener
Ac=f'[open (\\ c _ (case [#equalsData poster (case [#unConstrData c] (\\ kt {pay("kt",W,"[#constrData tag nil]")}))] #chooseList))]'
Rf=f'(\\ _ _ (case {LE(first("bnd"))} tag))'
out['early-first']=early(f'(case [(case [#unMapData {SIG}] (\\ _ (case fields {Ac} {Rf}))) bnd] error unit)')
for n,s in out.items(): Path(n+'.src').write_text(s+'\n'); print(n,s.count('(')-s.count(')'),s.count('[')-s.count(']'))
