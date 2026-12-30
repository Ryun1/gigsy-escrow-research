s=open('/Users/xxxx/auto-research/gigsy-escrow-research/candidates/y0/research/w1.src').read()
def rep(s,a,c,n=1):
    assert s.count(a)==n,(s.count(a),a); return s.replace(a,c)
b=rep(s,' first [open (\\ a _ a)]','')
chain='[[open [open [open (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] tag))]]] range]'
b=rep(b,'(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] tag)',chain)
cred='(case [#unConstrData [first w]] #dropList)'
O={'n1':'(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] #dropList)',
   'n2':'(case [#unConstrData [open (\\ a _ a) w]] #dropList)',
   'n3':'[open (\\ a _ (case [#unConstrData a] #dropList)) w]'}
for k,v in O.items(): open('/Users/xxxx/auto-research/gigsy-escrow-research/candidates/y0/research/%s.src'%k,'w').write(rep(b,cred,v))
