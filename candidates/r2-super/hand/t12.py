from var import *
R=open('../public/ramosn-1941.src').read()
sc("z0",R)
# old EQ
eq="[#equalsData i14 (case [#unConstrData [i8 i32]] (\\ i34 (case i34 #headList #listData)))]"
assert eq in R
sc("z1",rep(R,(eq,"[#equalsData [#constrData i30 [#mkCons i14 i33]] [i8 i32]]")))
# inline both loops
sg="(case i19 [i4 [#equalsData i14]])"; assert sg in R
pay="[i4 [i1 (\\ i35 i36 (case [#equalsData i35 i32] false [#lessThanEqualsInteger (case i25 i2) (case i36 i2)]))]]"; assert pay in R
P2="[i3 [i1 (\\ i35 i36 t s (case (case [#equalsData i35 i32] false [#lessThanEqualsInteger (case i25 i2) (case i36 i2)]) [(case t s) s] (\\ y unit)))]]"
S2="(case i19 [i3 (\\ h t s (case [#equalsData i14 h] [(case t s) s] (\\ y unit)))])"
e=rep(R,(sg,S2),(pay,P2),("[(\\ i4 [i1","[i1"),(" [i3 (\\ i40 i41 i42 (case [i39 i40] [(case i41 i42) i42] (\\ i43 unit)))]",""))
e=e.replace("]) (\\ i39)]","]")
open('hand/zz.src','w').write(e); print(e[-330:])
def app_at(s,i):
    d=0
    for j in range(i,len(s)):
        d+=s[j] in "(["; d-=s[j] in ")]"
        if d==0: return j
def unlet(s,v):
    i=s.index("[(\\ "+v+" "); j=app_at(s,i); k=app_at(s,i+1)
    return s[:i]+s[i+len("[(\\ "+v+" "):k]+s[j+1:]
b=rep(R,(sg,S2),(pay,P2)); b=unlet(b,"i4"); sc("z2",b)
b=rep(R,(pay,P2)).replace(sg,S2.replace("(\\ y unit)","(\\ y QQ)"))
b=unlet(b,"i4")
# input loop inside the signer success branch
i=b.index("[(\\ i20 "); j=app_at(b,i); k=app_at(b,i+1); body=b[i+len("[(\\ i20 "):k]; loop=b[k+1:j].strip()
c=b[:i]+body.replace("QQ","[(\\ i20 unit) "+loop+"]")+b[j+1:]
sc("z3",c)
