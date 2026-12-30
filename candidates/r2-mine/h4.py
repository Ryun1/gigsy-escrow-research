from h import *
B=open('../gigsy-217.src').read().strip()
def sub(name,*rs):
    s=B
    for a,b in rs:
        assert s.count(a)>=1,(name,a); s=s.replace(a,b)
    go(name,s)
# whole-credential self-award check (ramosn236)
X=B[B.index("[f0 [f0 (case (case tag"):B.index("\n     (case signers")]
SG="(case signers [find (\\ x x) [f0 datum] true])"
sub('wrapcred',(X,X[4:-1]),(SG,f"[#constrData 0 [#mkCons {SG} nil]]"))
# definitions through constr/case (iamwilco224)
i=B.index("(\\ ctx (let (")+len("(\\ ctx (let ("); 
F0B="(\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1B="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
sub('letc',("(let (datum [f0 [f1 purpose]] funded ","(letc (datum [f0 [f1 purpose]] funded "))
s=B.replace("(\\ ctx (let (f0 "+F0B+" f1 "+F1B+" find ","(\\ ctx (letc (f0 "+F0B+" f1 "+F1B+" ada [#lookupCoin $ $]) (let (find ",1).replace(" ada [#lookupCoin $ $])\n",")\n",1); go('letc3',s)
# key-based find returning the list, separate later-lock search is the answer (Ennyw234)
FI=B[B.index("find ("):B.index(" ada [#lookup")]
PK="find (\\ k v c l [(\\ s [s s l]) (\\ s l (case l (\\ h (case [#equalsData [k h] v] [s s] (\\ _ (case c l v)))) unit))]) c3 (\\ i [f0 [f0 [f1 i]]])"
s=B.replace(FI,PK)
a=s.index("(let (datum"); 
s=s[:a]+("(let (datum [f0 [f1 purpose]]) (case (case ins (\\ r _ [find f0 [f0 purpose] false [#unListData r]])) (\\ i t (let (funded [#lessThanEqualsInteger [ada [#unValueData [f1 [f1 i]]]]]) "
 "(case [#equalsData [f0 [f0 (case (case tag [#dropList 2 ins] [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]) (case fields (\\ w r r1 _ [find (\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o])) w r [#unListData r1]]) purpose))]] (case signers (\\ r _ [find (\\ x x) [f0 datum] true [#unListData r]]))] [find c3 [c3 i] false t])")
go('postcheck',s)
