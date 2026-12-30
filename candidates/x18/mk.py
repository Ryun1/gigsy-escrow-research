import sys
# pieces shared by the variants; T1.. differ in how the shared descent is entered
HEAD='''(let (W (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])) O (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))))
[O [O (\\ ins tx cr (case cr (\\ red more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl _ _ BODY)]]))]))))]])'''
SIG='(case u [W [#equalsData cre]])'
OUTS='(case tx (\\ _ #headList))'
def pay(t='ct'): return '[W [#equalsData [#constrData '+t+' [#mkCons w [#mkCons [O (\\ _ #headList) [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]] [#unListData (data 82d87980d87a80)]]]]] '+OUTS+']'
LE='[#lessThanEqualsInteger [#unIData %s] [#unIData [#headList dl]]]'
V={}
# a: our chooseList ending for both paths; redeemer or range entered whole
K='(\\ y _ (case [#unConstrData y] (\\ ct ks (case (case fs (\\ w _ [#equalsData cre ['+pay()+' ks]]) '+LE%'[#headList ks]'+') #chooseList))))'
V['a1']='(case [#dropList 6 tx] (\\ range u (case [#unConstrData red] (\\ tag fs (case [(case [#unMapData '+SIG+'] (\\ _ [O [O '+K+'] (case tag red range)])) fs] error unit)))))'
V['a2']=V['a1'].replace('[#equalsData cre ['+pay()+' ks]]','[#equalsData ['+pay()+' ks] cre]')
# b: award enters by its field list, refund by the fields from range on; one opening less for the award
K2='(\\ y _ (case [#unConstrData y] (\\ ct ks (case (case fs (\\ w _ [#equalsData cre ['+pay()+' ks]]) [O (\\ s _ '+LE%'s'+') [#headList ks]]) #chooseList))))'
V['b1']='(case [#unConstrData red] (\\ tag fs (case [(case [#unMapData (case [#dropList 7 tx] [W [#equalsData cre]])] (\\ _ (case (case tag fs [#dropList 6 tx]) [O '+K2+'])) ) fs] error unit)))'
for n,b in V.items(): open(n+'.src','w').write(HEAD.replace('BODY',b)+'\n')
print(*[n+'.src' for n in V])
