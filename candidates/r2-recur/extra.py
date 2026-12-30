"""Three designs that change what the searches are given, not how they recurse."""
import sys; sys.path.insert(0,'lab'); sys.path.insert(0,'candidates/r2-recur')
from gen import *
base=lambda ret,vv="v":(lambda R:f"(case [#equalsData [k h] {vv}] [(\\ z (case c (case {chk(OUTH,'[f0 [f0 z]]')} z) z)) {R}] (case c [f1 h] {ret}))")
INP="(case ins [find f0 [f0 purpose] false])"
D={}
# A: the self-award test is the inputs search's flag (false = good); payouts and signers return unit and chain
pre="(let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [find f0 [f0 purpose] (case fields (\\ a _ [#equalsData [f0 [f0 a]] [f0 datum]]) false)])]]]]) (case (case (case tag (case ins (\\ _ #tailList)) [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]) (case fields [find %s] unit)) (case signers [find (\\ x x) [f0 datum] true])))"%K
D["selfaward-as-flag"]=prog(f"(\\ k v c raw _ {fix('ws',U,base('unit'))})","x",None,"x",pre=pre)
# B: every value searched for is the first field of something (purpose, datum, redeemer): find opens it
f=f"(\\ k u c raw _ [(\\ v {fix('ws',U,base('v'))}) [f0 u]])"
D["find-opens-value"]=prog(f,"(case ins [find f0 purpose false])",None,"(case signers [find (\\ x x) datum true])",outs=f"(case fields (\\ _ [find {K} red]) purpose)")
# C: same, opened at every step
D["find-opens-value-each-step"]=prog(f"(\\ k v c raw _ {fix('ws',U,base('[f0 v]','[f0 v]'))})","(case ins [find f0 purpose false])",None,"(case signers [find (\\ x x) datum true])",outs=f"(case fields (\\ _ [find {K} red]) purpose)")
# D: self-award test inside the payout key; no final comparison
K2="(\\ o (case [#equalsData [f0 [f0 [f0 o]]] [f0 datum]] (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]) datum))"
pre="(let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData [f1 %s]]]]) (case (case (case tag (case ins (\\ _ #tailList)) [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]) (case fields [find %s] unit)) (case signers [find (\\ x x) [f0 datum] true])))"%(INP,K2)
D["selfaward-in-key"]=prog(f"(\\ k v c raw _ {fix('ws',U,base('unit'))})","x",None,"x",pre=pre)
# E: own then first lock with own credential, equality with own is the signers flag
f=f"(\\ k v c raw _ {fix('ws',U,lambda R:f'(case [#equalsData [k h] v] {R} (case c error h))')})"
pre=f"(let (datum [f0 [f1 purpose]] own (case ins [find f0 [f0 purpose] true]) lock (case ins [find {CRED} [f0 [f0 [f1 own]]] true]) funded [#lessThanEqualsInteger [ada [#unValueData [f1 [f1 lock]]]]]) @CORE)"
D["first-lock-eq-as-flag"]=prog(f,"x",K,"(case signers [find (\\ x x) [f0 datum] [#equalsData own lock]])",O=3,fall="range",pre=pre)
for n,s in D.items():
    t=uplc.parse(s)
    try:
        r=cost.score(t); ref_ok=all(fz(t,c) for c in ctx.REFUNDS) if (fz:=lambda t,c:uplc.evaluate(t,c)[0]==("unit",())) else 0
        print(r["award"],r["bits"],"bits",round(r["steps"],1),"steps",r["bytes"],"bytes",n,"refunds",ref_ok); Path(f"candidates/r2-recur/{n}.src").write_text(s+"\n")
    except (uplc.Fail,AssertionError) as e: print("FAIL",n,repr(e))
