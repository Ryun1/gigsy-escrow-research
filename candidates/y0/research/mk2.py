b=open('../../x0/base-11153.src').read()
def rep(s,a,c):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,c)
# take the redeemer tag as the payment's constructor number, and let the search's hit (headList) eat the credential's fields
i=b.index('[search [#equalsData [#constrData kt '); j=b.index('))] (case rest error extra)')
S=b[i:j].replace('#constrData kt','#constrData tag')
new='['+S+' (case [#unConstrData [first w]] #dropList)]'
v=b[:b.index('(case [#unConstrData [first w]] (\\ kt ')]+new+b[j+2:]
v=rep(v,'(case tag (case fields (\\ w extra ','(case fields (\\ w extra ')
v=rep(v,'(case rest error extra))))','(case rest error extra)))')
v=rep(v,'[#unIData [#headList dl]]] fields)','[#unIData [#headList dl]]] tag)')
open('w1.src','w').write(v)
def swap(s): return rep(s,'[#equalsData poster [','[#equalsData poster [')
