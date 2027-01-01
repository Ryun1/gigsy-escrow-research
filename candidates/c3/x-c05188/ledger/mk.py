"""Writes the variants of this folder from the best programs. Each replaces one part by what a ledger fact allows."""
from pathlib import Path
H=Path(__file__).resolve().parent; C=H.parent.parent
best={n:(C/n/f'best-{p}.src').read_text() for n,p in dict(shop=5935,swap=6230,secret=2234,owner=3350).items()}
best['time-lock']=(C/'time-lock/best-4996.src').read_text()
def w(name,base,*subs,note=''):
    t=best[base]
    for o,p in subs:
        assert t.count(o)==1,(name,o,t.count(o)); t=t.replace(o,p)
    (H/f'{name}.src').write_text((f'; {note}\n' if note else '')+t)
T='time-lock'
for b in best: w('base-'+b,b)
w('t-drop6',T,('[(\\ s [(case [#unListData (case (case [#unConstrData tx] (\\ _ [#dropList 7])) (\\ range (case [#lessThanInteger [#unIData (case [g [g [#unConstrData range]]] (\\ _ #headList))] [#unIData [#headList r9]]] #headList)))] s) s])',
  '[(\\ l (case [#lessThanInteger [#unIData (case [g [g [g l]]] (\\ _ #headList))] [#unIData [#headList r9]]] [(\\ s [(case [#unListData [#headList [#dropList 2 l]]] s) s])'),
  ('s) s] unit))]','s) s] unit))])) (case [#unConstrData tx] (\\ _ [#dropList 6]))]'))
w('t-ascend',T,('(case [#equalsData x owner] [(case r s) s] unit)','(case [#lessThanByteString [#unBData x] [#unBData owner]] (case [#equalsData x owner] error unit) [(case r s) s])'))
w('t-bytes',T,('[#equalsData x owner]','[#equalsByteString [#unBData x] [#unBData owner]]'))
w('UNSAFE-t-le',T,('#lessThanInteger','#lessThanEqualsInteger'),note='wrong when start = opens; only here to price it')
pick='(case val (case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList)))'
look='[#lookupCoin $ $ [#unValueData '+pick+']]'
w('s-first-twice','shop',(look,'(case (case [#unMapData (case (case [#unMapData '+pick+'] (\\ p _ p)) (\\ _ m m))] (\\ p _ p)) (\\ _ #unIData))'))
w('s-first-heads','shop',(look,'(case [#headList (case [#headList [#unMapData '+pick+']] (\\ _ #unMapData))] (\\ _ #unIData))'))
t=best['shop'].replace(look,'[(\\ v [(\\ e [#lookupCoin e e [#unValueData v]]) [#unBData (case [#headList [#unMapData v]] (\\ k _ k))]]) '+pick+']'); assert t!=best['shop']
(H/'s-name-from-value.src').write_text(t)
w('w-drop7','swap',('(\\ _ t i (case [#tailList i]','(\\ _ t i [(\\ u (case [#tailList i]'),('(case t (\\ _ #headList))','[#headList u]'),('[#dropList 8 t]','[#dropList 7 u]'),
  ('unit))])])]]]))]])','unit))])])]]])) [#tailList t]])]])'))
w('c-as-data','secret',('[#equalsByteString [#sha2_256 [#unBData v1]] [#unBData (case','[#equalsData [#bData [#sha2_256 [#unBData v1]]] (case'),('(\\ v3 #headList))]]','(\\ v3 #headList))]'))
w('o-bytes','owner',('[#equalsData x (case [#unConstrData d] (\\ t #headList))]','[#equalsByteString [#unBData x] [#unBData (case [#unConstrData d] (\\ t #headList))]]'))
# info as a value: one leftover [] less to skip
for n,f in (('w','swap'),('s','shop')):
    t=best[f]; a='(case [#tailList i] [o [o [o '; assert t.count(a)==1
    i=t.index(a); j=i+len('(case [#tailList i] '); d=0
    for k in range(j,len(t)):
        d+=(t[k] in '([')-(t[k] in ')]')
        if d==0: break
    X=t[j:k+1]; assert t[k+1]==')'
    t=t[:i]+'['+X.replace('_ _ _','_ _',1)+' (case i (\\ _ #headList))]'+t[k+2:]
    (H/f'{n}-info-as-value.src').write_text(t)
# the transaction's tag as the number to drop, in the owner
w('o-info-first','owner',('(case [#unConstrData tx] (\\ t [#dropList 8]))','(case (case [#unConstrData tx] #dropList) (\\ _ [#dropList 7]))'))
