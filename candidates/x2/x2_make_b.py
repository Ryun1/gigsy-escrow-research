def w(n,s): open('candidates/x2/'+n+'.src','w').write(s)
def bv(award,refund='(case [#lessThanEqualsInteger [#unIData [A [A [A range]]]] [#unIData [#headList d]]] tag)'):
    return '''(let (
 D (\\ k d (case [#unConstrData d] (\\ t f (case f k))))
 A [D (\\ h _ h)]
 F (\\ p d [(\\ s (case [#unListData d] [s s])) (\\ s h t (case [p h] (case t [s s]) #headList))])
) [D [D (\\ inputs x r
(case r (\\ red r
(case r [D (\\ own s _
(case s [D [D (\\ creator d _ _
(case [#dropList 6 x] (\\ range s
[(\\ r
(case (case [#unConstrData red] (\\ tag f (case f
  '''+award+'''
  '''+refund+''')))
 error unit)) (case s [F [#equalsData creator]])])))]]))]))))]])'''
MONEY='[D (\\ _ #headList) [F [D (\\ r o (case [#equalsData own r] false (constr 1 o)))] inputs]]'
PAY='[#equalsData [#constrData tag [#mkCons w [#mkCons '+MONEY+' [#unListData (data 82D87980D87A80)]]]]]'
EQ='[#equalsData creator [F '+PAY+' (case x (\\ _ #headList)) (case [#unConstrData [A w]] #dropList)]]'
w('b2-shared',bv('(\\ w e (case [#tailList [#unMapData r]] error (case '+EQ+' e)))'))
w('b3-shared',bv('(\\ w e (case e error (case '+EQ+' [#tailList [#unMapData r]])))'))
