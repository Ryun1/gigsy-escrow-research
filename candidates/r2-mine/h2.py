from h import *
B=open('../gigsy-217.src').read().strip()
def sub(name,*rs):
    s=B
    for a,b in rs:
        assert s.count(a)>=1,(name,a); s=s.replace(a,b)
    go(name,s)
FIND=B[B.index("find ("):B.index(" ada [#lookup")]
CASEF="(case fields [find (\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))] purpose)"
go('b0',B)
# tie the loop once (Posada): carry k v c as closure params of the tied function
sub('tie1',(FIND,"find (let (s (\\ s k v c l (case l (\\ h t (case [#equalsData [k h] v] [(\\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)) [s s k v c t]] (case c [f1 h] v)))))) (\\ k v c raw _ [s s k v c [#unListData raw]]))"))
# same loop, list case inside the worker (Ennyw234 shape)
sub('ew',(FIND,"find (\\ k v c raw _ [(\\ s [s s [#unListData raw]]) (\\ s l (case l (\\ h t (case [#equalsData [k h] v] [(\\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)) [s s t]] (case c [f1 h] v)))))])"))
# shared headList (ramosn236/Ennyw234)
sub('hd',("(\\ ctx (let (f0 (\\ x (case [#unConstrData x] (\\ _ #headList))) f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])","(\\ ctx (let (hd #headList f0 (\\ x (case [#unConstrData x] (\\ _ hd))) f1 (\\ x [hd (case [#unConstrData x] (\\ _ #tailList))])"))
# Posada/Ennyw234 f1
sub('pf1',("f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])","f1 (\\ x (case [#unConstrData x] (\\ _ f (case f (\\ _ #headList)))))"))
sub('pf1hd',("(let (f0 (\\ x (case [#unConstrData x] (\\ _ #headList))) f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])","(let (hd #headList f0 (\\ x (case [#unConstrData x] (\\ _ hd))) f1 (\\ x (case [#unConstrData x] (\\ _ f (case f (\\ _ hd)))))"))
# lov function (Ennyw)
sub('lov',("ada [#lookupCoin $ $]","ada (\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"),("[ada [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]","[#lookupCoin $ $ [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]"),("[ada [#unValueData [f1 o]]]","[ada o]")) if 0 else None
sub('lov2',("ada [#lookupCoin $ $]","ada (\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"),("[ada [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]","[ada (case ins [find f0 [f0 purpose] false])]"),("[ada [#unValueData [f1 o]]]","[ada o]"))
# ada bound late (ramosn230)
sub('adalate',(" ada [#lookupCoin $ $]",""),("(let (datum","(let (ada [#lookupCoin $ $] datum"))
# letc (iamwilco224)
s=B.replace("(\\ ctx (let (f0","(\\ ctx (let (f0",1)
# address first, then amount (Posada/Ennyw/ramosn236): key gives the address only; amount check when equal
# wrapped credential: constrData tag [signer..] (ramosn236)
# find own then post-check, last search is the answer, key-based find returning the list
PK="find (\\ k v l [(\\ s [s s l]) (\\ s l (case l (\\ h (case [#equalsData [k h] v] [s s] (\\ _ l))) unit))])"
