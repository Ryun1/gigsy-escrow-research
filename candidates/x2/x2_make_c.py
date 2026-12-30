b=open('candidates/x0/base-11153.src').read()
def sub(s,*rs):
    for a,c in rs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,c)
    return s
def w(n,s): open('candidates/x2/'+n+'.src','w').write(s)
# c1: branch on the fields; redeemer tag is the payment's number; credential tag is a dropList count
c1=sub(b,('(case tag (case fields (\\ w extra (case [#equalsData poster (case [#unConstrData [first w]] (\\ kt [search','(case fields (\\ w extra (case [#equalsData poster [search'),
 ('[#constrData kt','[#constrData tag'),('(case txr (\\ _ #headList))]))] (case rest error extra))))','(case txr (\\ _ #headList)) (case [#unConstrData [first w]] #dropList)]] (case rest error extra)))'),
 ('[#headList dl]]] fields)','[#headList dl]]] tag)'))
w('c1-fields',c1)
# c2: as c1, winner check with its arguments swapped (moves the poster behind the constant)
c2=sub(c1,('[#equalsData poster [search','[#equalsData [search'),('#dropList)]] (case rest','#dropList)] poster] (case rest')); w('c2-swap',c2)
# c3: base with arguments swapped
c3=sub(b,('[#equalsData poster (case [#unC','[#equalsData (case [#unC'),('(case txr (\\ _ #headList))]))]','(case txr (\\ _ #headList))])) poster]')); w('c3-swap',c3)
# c4: checks nested the other way: the leftover redeemers decide first
c4=sub(c1,('(case [#equalsData poster [search','(case rest error (case [#equalsData poster [search'),('(case rest error extra)','extra)')); w('c4-restfirst',c4)
N=('(\\ w extra ','(\\ w ')
c5=sub(c1,N,('(case rest error extra)','(case rest error #nullList)')); w('c5-null',c5)
c6=sub(b,N,('(case rest error extra)','(case rest error #nullList)')); w('c6-basenull',c6)
c7=sub(c5,('(case [#equalsData poster [search','(case rest error (case [#equalsData poster [search'),('(case rest error #nullList)','#nullList)')); w('c7-null-restfirst',c7)
c8=sub(c4,N,(' extra)',' #nullList)')) if False else None
# c8: chooseList extra rest (delay error): one builtin, fed by leftovers, checks both empty lists
Q='[#unMapData (case g [search [#equalsData poster]])]'
def lift(s):
    """the ending moves outside the redeemers case, whose leftover tail then a dead value are passed on"""
    return sub(s,('(case '+Q+' (\\ _ rest (case (case [#unC','(case [(case '+Q+' (\\ _ (case [#unC'),(' error unit)',')) (~ error)] error unit)'),('(case rest error extra)','#chooseList'),N)
def refund(s,v): return sub(s,('[#headList dl]]] '+v+')','[#headList dl]]] (\\ _ _ '+v+'))'))
c8=refund(lift(c1),'tag'); c8=sub(c8,(')) (~ error)] error unit)))',')) (~ error)] error unit)')); w('c8-choose',c8)
c9=sub(c8,('[#equalsData poster [search','[#equalsData [search'),('#dropList)]] #choose','#dropList)] poster] #choose')); w('c9-choose-swap',c9)
b8=refund(lift(b),'fields'); b8=sub(b8,(')) (~ error)] error unit)))',')) (~ error)] error unit)')); w('b8-basechoose',b8)
