"""build.py: the layouts tried by hand, one .src each"""
W={}
G='(\\ p [#unConstrData (case p (\\ _ #headList))])'
LOOP='(\\ x r s (case [#equalsData x owner] [(case r s) s] unit))'
START='[#unIData (case [g [g [#unConstrData range]]] (\\ _ #headList))]'
def tl(tx,info,sig=None,datum=None,opens='[#unIData [#headList d]]',top='{B}'):
    sig=sig or f'(case (case {tx} (\\ _ [#dropList 7])) (\\ range (case [#lessThanInteger {START} {opens}] #headList)))'
    body=f'[(\\ s [(case [#unListData {sig}] s) s]) {LOOP}]'
    D=f'[g (case {info} (\\ _ g))]'
    b=(datum or '(case (case {D} #dropList) (\\ owner d {b}))').replace('{D}',D).replace('{b}',body)
    return f'(\\ c [(\\ g {top.replace("{B}",b)}) {G}])'
C='[#unConstrData c]'
# the context's fields as one named list: transaction its head, info its second element
W['tl-list']=tl('[#unConstrData [#headList f]]','(case f (\\ _ g))',top=f'(case {C} (\\ _ f {{B}}))')
# the opened context as a named pair, used by g and by tailList
W['tl-pair']=tl('[g q]','[g (case q (\\ _ #tailList))]',top=f'[(\\ q {{B}}) {C}]')
# context opened twice, the second time with the tag dropped
W['tl-twice-drop']=tl(f'[g {C}]',f'(case (case {C} #dropList) (\\ _ g))')
T4='(case (case [#unConstrData c] #dropList) (\\ tx r4 {B}))'
# refusal by a drop: too early drops the signers' field, and no later field is a list that holds the owner
W['tl-drop-difference']=tl('','[g r4]',top=T4,sig=f'[#headList (case (case [#unConstrData tx] (\\ _ [#dropList 7])) (\\ range [#dropList [#subtractInteger [#unIData [#headList d]] {START}]]))]')
# opens by case, its leftover [] eaten by a lambda
W['tl-opens-case']=tl('','[g r4]',top=T4,sig=f'(case (case [#unConstrData tx] (\\ _ [#dropList 7])) (\\ range (case d (\\ o (case [#lessThanInteger {START} [#unIData o]] (\\ _ #headList))))))')
# the datum's fields as one named list
W['tl-datum-list']=tl('[#unConstrData tx]','[g r4]',top=T4,datum='(case {D} (\\ _ d {b}))',opens='[#unIData (case d (\\ _ #headList))]').replace('x owner]','x [#headList d]]')
PICK='(case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList))'
O='(\\ k x (case (case [#unConstrData x] #dropList) k))'
def sw(F0,): return f'[(\\ o [o [o {F0}]]) {O}]'
def pay(test,left='_ _ _',info='(case [#tailList i] [o [o [o {F}]]])',outs='(case t (\\ _ #headList))',start='(case [#unListData {O}] [s s])',miss='(case r [s s])'):
    F=f'(\\ m f {left} [(\\ s {start.replace("{O}",outs)}) (\\ s [o (\\ a v r {test.replace("MISS",miss)})])])'
    return sw('(\\ _ t i '+info.replace('{F}',F)+')')
Q='[#lookupCoin [#unBData p] [#unBData [#headList g]] [#unValueData (case v '+PICK+')]]'
A='[#unIData (case g (\\ _ #headList))]'
W['swap-base']=pay(f'(case (case [#equalsData a m] false (case f (\\ p g [#lessThanEqualsInteger {A} {Q}]))) MISS unit)')
# a leftover [] as the answer for another address: [] and true both pick the second branch
W['swap-empty-miss']=pay(f'(case (case [#equalsData a m] e (case f (\\ p g [#lessThanInteger {Q} {A}]))) unit MISS)',left='e _ _')
# info as an argument, no leftover from it
W['swap-info-arg']=pay(f'(case (case [#equalsData a m] false (case f (\\ p g [#lessThanEqualsInteger {A} {Q}]))) MISS unit)',left='_ _',info='[o [o [o {F}]] (case i (\\ _ #headList))]')
# the datum opened to the end by three cases, the amount named
Q3='[#lookupCoin [#unBData p] [#unBData n] [#unValueData (case v '+PICK+')]]'
W['swap-three-cases']=pay(f'(case (case [#equalsData a m] false (case f (\\ p g (case g (\\ n w (case w (\\ q _ [#lessThanEqualsInteger [#unIData q] {Q3}]))))))) MISS unit)')
# the amount's own leftover [] read by #nullList: enough gives true, too little drops it for false
W['swap-null-end']=pay(f'(case (case [#equalsData a m] false (case f (\\ p g (case g (\\ n w (case w (\\ q (case [#lessThanInteger {Q3} [#unIData q]] #nullList (\\ _ false))))))))) MISS unit)')
# the miss hands over the rest itself, the hit ends in a function, thrown away outside
F='(\\ m f _ _ _ [(\\ _ unit) [(\\ s (case [#unListData (case t (\\ _ #headList))] [s s])) (\\ s [o (\\ a v r (case (case (case [#equalsData a m] false (case f (\\ p g [#lessThanEqualsInteger '+A+' '+Q+']))) r unit) [s s]))])]])'
W['swap-rest-is-answer']=sw('(\\ _ t i (case [#tailList i] [o [o [o '+F+']]]))')
if __name__=='__main__':
    for n,s in W.items(): open(f'{n}.src','w').write(s+'\n')
