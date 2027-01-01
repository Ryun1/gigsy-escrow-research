from vary import go
G=lambda s:f'(\\ x m z [(\\ h [(case [#unListData {s}] h) h]) (\\ y n h (case [#equalsByteString [#unBData x] [#unBData y]] [(case n h (case m z)) h] m))])'
R=lambda K,s='s':f'[(\\ g [(\\ _ unit) [(case [(case {K} g) g] g) g]]) {G(s)}]'
info='(case r (\\ _ #headList))'
K0=f'[#unListData (case [#unConstrData [#headList (case [#unConstrData {info}] #dropList)]] (\\ _ #headList))]'
Kt=f'[#unListData (case [#unConstrData [#headList (case [#unConstrData {info}] (\\ _ #tailList))]] (\\ _ #headList))]'
KJ='[#unListData (case (case [j r] (\\ _ j)) (\\ _ #headList))]'
J='(\\ p [#unConstrData (case p (\\ _ #headList))])'
C={'drop':'(case (case [#unConstrData c] #dropList) (\\ tx r %s))','pair':'(case [#unConstrData c] (\\ _ f (case f (\\ tx r %s))))'}
cell='(case (case [#unConstrData tx] (\\ _ [#dropList 8])) (\\ s _ %s))'
v=[]
for n,c in C.items():
    v+=[(n+' as is','(\\ c '+c%(cell%R(K0))+')'),(n+' info by tailList','(\\ c '+c%(cell%R(Kt))+')'),(n+' helper j','(\\ c '+c%(f'[(\\ j {cell%R(KJ)}) {J}]')+')'),
        (n+' signers found per key','(\\ c '+c%R(K0,'[#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]')+')'),
        (n+' signers named','(\\ c '+c%(f'[(\\ s {R(K0)}) [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]')+')')]
print('two-of-three'); [print('%.3f %d %.1f %s'%x[:4]) for x in go('two-of-three',v)]
o1='(\\ k x (case (case [#unConstrData x] #dropList) k))'; o2='(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))'
sw=lambda i,o:f'[(\\ o [o [o (\\ _ t i (case [#tailList [#unMapData [#headList (case [#tailList t] (\\ outs [(\\ s (case [#unListData outs] [s s])) (\\ s [o (\\ a v r (case [#tailList i] {i("(case (case [#equalsData a m] false (case f (\\ p g (case g (\\ n h [#lessThanEqualsInteger [#unIData [#headList h]] [#lookupCoin [#unBData p] [#unBData n] [#unValueData [#headList v]]]]))))) (case r [s s]) [#dropList 6])")}))])]))]]] error unit))]]) {o}]'
tag=lambda b:f'[o [o [o (\\ m f _ _ _ {b})]]]'
skip=lambda b:f'[o (\\ _ l (case l [o [o (\\ m f _ _ _ {b})]]))]'
print('swap'); [print('%.3f %d %.1f %s'%x[:4]) for x in go('swap',[('s1',sw(tag,o1)),('pair opener, reference skipped by hand',sw(skip,o2))])]
sh=lambda ch,o:f'[(\\ o [o [o (\\ _ t ri (case (case [#tailList [#unMapData [#headList [#dropList 8 t]]]] error [#tailList ri]) {ch}))]]) {o}]'
D='(\\ seller rest [(\\ s (\\ _ _ [(case [#unListData (case t (\\ _ #headList))] s) s])) [o (\\ addr val r s (case (case [#equalsData addr seller] true [#lessThanInteger [#lookupCoin $ $ [#unValueData [#headList val]]] [#unIData [#headList rest]]]) (\\ _ unit) [(case r s) s]))]])'
print('shop'); [print('%.3f %d %.1f %s'%x[:4]) for x in go('shop',[('h0',sh(f'[o [o [o {D}]]]',o1)),('pair opener, reference skipped by hand',sh(f'[o (\\ _ l (case l [o [o {D}]]))]',o2))])]
