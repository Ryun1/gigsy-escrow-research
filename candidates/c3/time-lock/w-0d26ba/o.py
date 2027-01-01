W='candidates/c3/time-lock/w-0d26ba/'
O=r'(\ k x (case (case [#unConstrData x] #dropList) k))'
N=r'(\ k x (case (case [#unConstrData x] (\ _ l l)) k))'
LT=r'(case [#lessThanInteger %s [#unIData [#headList q]]] #headList)'
KT=r'(\ kind _ _ '+LT%r'[#unIData (case [#unConstrData kind] (\ _ #headList))]'+')'
def st(sig,hit='unit'): return r'[(\ s (case [#unListData %s] [s s])) (\ s x r (case [#equalsData x owner] (case r [s s]) %s))]'%(sig,hit)
S={}
wrap=lambda b,o=O: r'[(\ o %s) %s]'%(b,o)
sigA='(case [#dropList 6 t] [o [o '+KT+']])'
sig3=r'(case (case [#unConstrData tx] (\ _ [#dropList 7])) [o [o '+KT+']])'
kd=lambda sig,n: r'[o [o [o (\ owner q %s%s)]]]'%('_ '*n,st(sig))
# p1: context and transaction opened in one go; info with the empty tail left behind it
S['p1']=wrap(r'[o [o (\ _ t r (case [#tailList r] %s))]]'%kd(sigA,3))
# p2: info taken out as a value, so one empty tail less
S['p2']=wrap(r'[o [o (\ _ t r [%s (case r (\ _ #headList))])]]'%kd(sigA,2))
# p3: the transaction named and opened on its own
S['p3']=wrap(r'[o (\ tx r [%s (case r (\ _ #headList))])]'%kd(sig3,2))
# p4: opener that keeps every field, so the kind can use it and the info can't
S['p4']=wrap(r'[o [o (\ _ t r [[o (\ _ l (case l [o [o (\ owner q _ _ '%()+st(r'(case [#dropList 6 t] [o [o [o (\ time _ _ _ '+LT%'[#unIData time]'+')]]])')+r')]]))] (case r (\ _ #headList))])]]',N)
if __name__=='__main__':
    for n,s in S.items(): open(W+n+'.src','w').write(s+'\n')
