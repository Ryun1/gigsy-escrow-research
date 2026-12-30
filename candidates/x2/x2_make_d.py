b=open('candidates/x0/base-11124.src').read()
def sub(s,*rs):
    for a,c in rs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,c)
    return s
def w(n,s): open('candidates/x2/'+n+'.src','w').write(s)
CR='[#unConstrData (case [#unConstrData w] (\\ _ #headList))]'
# d1: branch on the fields; redeemer tag = payment's number (and NoDatum's number); credential tag = dropList count
d1=sub(b,('(case tag (case fields (\\ w extra','(case fields (\\ w extra'),('(case '+CR+' (\\ kt [search','[search'),('[#constrData kt','[#constrData tag'),
 ('(case txr (\\ _ #headList))]))] rest)))','(case txr (\\ _ #headList)) (case '+CR+' #dropList)]] rest))'),('[#headList dl]]] fields)','[#headList dl]]] tag)'))
w('d1-fields',d1)
# UNSAFE-d2: as d1 but the credential tag stays the payment's number, so the redeemer tag only sits in the datum field: Constr 1 [w, hash] pays a datum hash
d2=sub(b,('(case tag (case fields (\\ w extra','(case fields (\\ w extra'),('#headList))]))] rest)))','#headList))]))] rest))'),('[#headList dl]]] fields)','[#headList dl]]] tag)'))
w('UNSAFE-d2',d2)
# d3: d1 with first shared
F='(case [#unConstrData %s] (\\ _ #headList))'
d3=sub(d1,(F%'w','[first w]'),(F%'bnd','[first bnd]'),('search (\\ test raw','first [open (\\ a _ a)] search (\\ test raw')); w('d3-first',d3)
