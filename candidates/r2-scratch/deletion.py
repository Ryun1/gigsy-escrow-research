"""Marginal price of each job: delete it from the 217-byte record (UNSAFE on purpose; estimation only)."""
import sys; sys.path.insert(0,'lab')
import uplc,cost
H="(\\ ctx (let (f0 (\\ x (case [#unConstrData x] (\\ _ #headList))) f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))]) "
FIND="find (\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)) (case t [s s])] (case c [f1 h] v)))]) "
FINDN="find (\\ k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] (case t [s s]) h))]) "
ADA="ada [#lookupCoin $ $]) "
OPEN=" (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers "
LET="(let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]]) "
TIME="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
PAY="[find (\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))]"
SIG="(case signers [find (\\ x x) [f0 datum] true])"
END=" unit))))))))))))))))"
def body(LET=LET,TIME=TIME,PAY=PAY,SIG=SIG): return LET+"(case [#equalsData [f0 [f0 (case (case tag (case ins (\\ _ #tailList)) "+TIME+") (case fields "+PAY+" purpose))]] "+SIG+"]"+END
V={}
V['record']=H+FIND+ADA+OPEN+body()
# no one-lock: find returns the element; signature result is the signer, output search returns o -> f0 o
V['no one-lock']=H+FINDN+ADA+OPEN+LET.replace(' false]',']').replace('[f1 (case ins','[f1 [f1 (case ins').replace(')]]]])',')]]]]])')+"(case [#equalsData [f0 [f0 [f0 (case (case tag (case ins (\\ _ #tailList)) "+TIME+") (case fields (\\ w _ [find (\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o])) w]) purpose))]]] (case signers [find (\\ x x) [f0 datum]])]"+END
V['no deadline (refund always passes)']=H+FIND+ADA+OPEN+body(TIME="false")
V['no signature']=H+FIND+ADA+OPEN.replace("(\\ range signers ","(\\ range _ ")+body(SIG="[f0 datum]")
V['no self-award']=H+FIND+ADA+OPEN+LET+"[(\\ _ _ unit) (case (case tag (case ins (\\ _ #tailList)) "+TIME+") (case fields "+PAY+" purpose)) "+SIG+"]"+")"*15
V['no lovelace']=H+FIND+")"+OPEN+LET.split('funded')[0]+"own (case ins [find f0 [f0 purpose] false])) "+"(case [#equalsData [f0 [f0 (case (case tag (case ins (\\ _ #tailList)) "+TIME+") (case fields [find f0] purpose))]] "+SIG+"]"+END
V['no one-lock, no deadline']=V['no one-lock'].replace(TIME,'false')
NL=lambda sig=SIG:"own (case ins [find f0 [f0 purpose]])) (case [#equalsData [f0 [f0 [f0 (case (case tag (case ins (\\ _ #tailList)) TT) (case fields (\\ w _ [find f0 w]) purpose))]]] (case signers [find (\\ x x) [f0 datum]])]"+END
V['no one-lock, no lovelace']=H+FINDN+")"+OPEN+LET.split('funded')[0]+NL().replace('TT',TIME)
V['no one-lock, no lovelace, no deadline']=H+FINDN+")"+OPEN+LET.split('funded')[0]+NL().replace('TT','false')
for k,s in V.items():
    try:
        t=uplc.parse(s); r=cost.score(t)
        print(f"{k:38} {r['award']:6} bits {r['bits']} steps {r['steps']:.0f} exec {r['award']-44*r['bytes']}")
    except Exception as e: print(k,type(e),e)
