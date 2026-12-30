b=open('../../x0/base-11253.src').read()
def rep(s,a,c):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,c)
E1='(case [#unConstrData [first2 w22]] (\\ kt23 (case kt23 #headList)))'
v=rep(b,'(case res25 [open1 (\\ u26 money27 u28 (case [#unMapData rd18] ','(case [#unMapData rd18] ')
v=rep(v,'(case txr5 (\\ u30 #headList))])))]))','(case txr5 (\\ u30 #headList))])))')
v=rep(v,'[#headList money27]','[open1 (\\ u26 #headList) [#headList res25]]')
open('v1.src','w').write(v)
E2='[#headList (case [#unConstrData [first2 w22]] #dropList)]'
open('v2.src','w').write(rep(v,E1,E2)); open('v3.src','w').write(rep(b,E1,E2))
