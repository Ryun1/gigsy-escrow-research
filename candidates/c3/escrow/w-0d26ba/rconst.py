"""rconst.py: only the refund opens the range, the payment's last two fields are m1's constant, and the redeemer's tag is proved. No search."""
from pathlib import Path
from early import S,O,H,VAL,OUT,D,SIG,LE,first
from ronly import frame
C='[#unListData (data 82d87980d87a80)]'
pay=lambda k,W:f'[search [#equalsData [#constrData {k} [#mkCons {W} [#mkCons {VAL} {C}]]]] {OUT}]'
f1=first('w')
R=lambda r:f'[open [open [open (\\ s _ _ _ (case {LE("s")} {r}))]]]'
SP=lambda a,r:f'(case [#unConstrData red] (\\ tag fields (case fields {a} {r})))'
MAP=f'[#unMapData {SIG}]'
END=lambda x,arg:f'(case [(case {MAP} (\\ _ {x})) {arg}] error unit)'
drop=f'(case [#equalsData poster [{pay("tag","w")} (case [#unConstrData {f1}] #dropList)]] %s)'
kt=f'(case [#equalsData poster (case [#unConstrData {f1}] (\\ kt {pay("kt","w")}))] #chooseList)'
out={}
# a: the tag is the payment's, dropList proves the key
out['rc-a']=frame('late',END(SP(f'(\\ w {drop%"#chooseList"})',f'(\\ _ {R("tag")})'),'range'),'_')
# b: a case on the tag proves it
out['rc-b']=frame('late',END(SP(f'(case tag (\\ w {kt}))',f'(\\ _ {R("tag")})'),'range'),'_')
# c: the branch is the tag; the refund's fields are the answer, so extra ones fail
out['rc-c']=frame('late',END(f'(case [#unConstrData red] (\\ tag (case tag (\\ fields (case fields (\\ w {kt}))) (\\ fields _ {R("fields")}))))','range'),'_')
# d: a1's ending: the map comes after the payment
SPd=f'(case [#unConstrData red] (\\ tag fields (case fields (\\ w ex {drop%"(\\ m [#chooseList ex m range])"}) [{R("(\\ _ tag)")} range])))'
out['rc-d']=frame('late',f'(case [{SPd} [#tailList {MAP}]] error unit)','_')
for n,s in out.items(): Path(n+'.src').write_text(s+'\n'); print(n,s.count('(')-s.count(')'),s.count('[')-s.count(']'))
