"""mk.py: writes the opener-and-loop forms for shop and swap"""
O=r'(\ k x (case (case [#unConstrData x] #dropList) k))'
OB=r'(\ k x [(case (case [#unConstrData x] #dropList) k) k])'
KK=r'(\ k x (case (case [#unConstrData x] #dropList) [k k]))'
OUT=r'[#unListData (case t (\ _ #headList))]'
P=r'(case v (case [#unMapData [#headList [#dropList 8 t]]] (\ _ #chooseList)))'
T={'shop':r'(case (case [#equalsData a m] false [#lessThanEqualsInteger [#unIData [#headList f]] [#lookupCoin $ $ [#unValueData PP]]])'.replace('PP',P)+')',
'swap':r'(case (case [#equalsData a m] false (case f (\ p g [#lessThanEqualsInteger [#unIData (case g (\ _ #headList))] [#lookupCoin [#unBData p] [#unBData [#headList g]] [#unValueData PP]]])))'.replace('PP',P)}
T['shop']=T['shop'][:-1]
def two(t,miss,hit): return t+' '+miss+' '+hit+')'
F={}
# handlers get themselves first
F['selffirst']=lambda t: r'[(\ o [o (\ _ [o (\ _ _ t i (case [#tailList i] [o (\ _ [o (\ _ [o (\ _ m f _ _ _ (case %s [o (\ s a v r %s)]))])])]))])]) %s]'%(OUT,two(t,'(case r [o s])','unit'),KK)
# the search takes the list and hands its handler back; a miss is [j k] on the rest that waits
F['jk']=lambda t: r'[(\ o [(\ j [o [o (\ _ t i (case [#tailList i] [o [o [o (\ m f _ _ _ [j (\ a v k %s) %s])]]]))]]) (\ k l (case l (\ x [o k x k])))]) %s]'%(two(t,'[j k]',r'(\ _ unit)'),OUT,O)
# opener swallows the empty rest in the chain; outputs, context and transaction by their own dummy (counted dead: see memo)
# back, the search returned by the chain as a value
F['float-back']=lambda t: r'[(\ o [o [o (\ _ t _ i [(case %s (case [#tailList i] [o [o [o (\ m f _ _ _ _ _ _ [o (\ a v k r %s)])]]])) ])]]) %s]'%(OUT,two(t,'(case r [o k])',r'(\ _ _ unit)'),OB)
F['float-back']=lambda t: r'[(\ o [o [o (\ _ t _ i (case %s (case [#tailList i] [o [o [o (\ m f _ _ _ _ _ _ [o (\ a v k r %s)])]]])))]]) %s]'%(OUT,two(t,'(case r [o k])',r'(\ _ unit)'),OB)
if __name__=='__main__':
    for n in T:
        for f in F: open(f'{n}-{f}.src','w').write(F[f](T[n])+'\n')
