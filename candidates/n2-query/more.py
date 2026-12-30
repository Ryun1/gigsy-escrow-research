"""Plans outside plan.py's product: accessor in place of the flag, count, nested own-scan per output, role exchange on signers, lower bounds."""
import sys
from plan import *
import check
AW="(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ zero ins (case [#dropList 7 ins] (\\ range signers BODY))))))))))))"
WR=lambda s:f"[#constrData zero [#mkCons {s} nil]]"
D="datum [f0 [f1 purpose]]"; X="(case tag (case ins (\\ _ #tailList)) [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]])"
FD=lambda own:f"funded [#lessThanEqualsInteger [ada [#unValueData [f1 {own}]]]]"
K="(\\ o (case [funded [ada [#unValueData [f1 o]]]] red [f0 o]))"; ADA="ada [#lookupCoin $ $]"
def mk(lets,blets,body): return "(\\ ctx (let ("+" ".join(lets)+") "+AW.replace("BODY","(let ("+" ".join(blets)+") "+body+")")+"))"
P={}
ACC="find (\\ j k v raw _ "+WALK%"(case [#equalsData [k h] v] [(\\ z (case [#equalsData [j h] [j z]] z)) (case t [s s])] h)"+")"
P["accessor"]=mk([F0,F1,ACC,ADA],[D,FD("[f1 (case ins [find (\\ i [f0 [f0 [f1 i]]]) f0 [f0 purpose]])]")],
  f"(case [#equalsData [f0 [f0 (case {X} (case fields (\\ win rest (case rest error [find (\\ x x) {K} win])) purpose))]] {WR('(case signers [find (\\ x x) (\\ x x) [f0 datum]])')}] unit)")
# accessor, but the skipped row is compared with the search value's own key: outputs and signers pass k twice through a doubling call
P["accessor-shared-id"]=mk([F0,F1,ACC,ADA],["id (\\ x x)",D,FD("[f1 (case ins [find (\\ i [f0 [f0 [f1 i]]]) f0 [f0 purpose]])]")],
  f"(case [#equalsData [f0 [f0 (case {X} (case fields (\\ win rest (case rest error [find id {K} win])) purpose))]] {WR('(case signers [find id id [f0 datum]])')}] unit)")
row=FIND["row"]
SEL=f"(case {X} (case fields (\\ win rest (case rest error [find {K} win])) purpose))"
SIG="(case signers [find (\\ x x) [f0 datum]])"
CNT="[(\\ g (case ins (\\ raw _ [g g [#unListData raw]]))) (\\ g l (case l (\\ h t [#addInteger [g g t] (case [#equalsData [cred h] [cred own]] 0 1)]) 0))]"
P["count"]=mk([F0,F1,CR,row,ADA],["own (case ins [find f0 [f0 purpose]])",D,FD("[f1 own]")],f"(case {CNT} error (case [#equalsData [f0 [f0 {SEL}]] {WR(SIG)}] unit))")
flag=FIND["flag"]; OWN="(case ins [find f0 [f0 purpose] false])"; SIGF="(case signers [find (\\ x x) [f0 datum] true])"
KI=f"(\\ o (case [#lessThanEqualsInteger [ada [#unValueData [f1 {OWN}]]] [ada [#unValueData [f1 o]]]] red [f0 o]))"
P["nested-own-per-output-SAFE"]=mk([F0,F1,flag,ADA],[D],f"(case [#equalsData [f0 (case {X} (case fields [find {KI}] {OWN}))] {WR(SIGF)}] unit)")
P["UNSAFE-nested-own-per-output"]=mk([F0,F1,flag,ADA],[D],f"(case [#equalsData [f0 (case {X} (case fields [find {KI}] purpose))] {WR(SIGF)}] unit)")
P["own-let-fallback-own"]=mk([F0,F1,flag,ADA],[D,"own "+OWN],f"(case [#equalsData [f0 (case {X} (case fields [find (\\ o (case [#lessThanEqualsInteger [ada [#unValueData [f1 own]]] [ada [#unValueData [f1 o]]]] red [f0 o]))] own))] {WR(SIGF)}] unit)")
P["base-ada-late"]=(R/"candidates/lead-b/zero-best.src").read_text()
P["UNSAFE-bound-no-antijoin-row"]=mk([F0,F1,row,ADA],[D,FD("[f1 (case ins [find f0 [f0 purpose]])]")],f"(case [#equalsData [f0 [f0 {SEL}]] {WR(SIG)}] unit)")
P["UNSAFE-bound-no-antijoin-double"]=mk([F0,F1,row,ADA],[D,"own (case ins [find f0 [f0 purpose]])",FD("[f1 (case ins [find (\\ i [f0 [f0 [f1 i]]]) [f0 [f0 [f1 own]]]])]")],f"(case [#equalsData [f0 [f0 {SEL}]] {WR(SIG)}] unit)")
if __name__=="__main__":
  for n,s in P.items():
    t=uplc.parse(s); r=cost.score(t); b=check.quick(t)
    (HERE/(n+".src")).write_text(s+"\n")
    print(f"{n:36} {r['award']} {r['bytes']}B {r['bits']}b steps {r['steps']:.0f} exec {r['award']-44*r['bytes']} quick {len(b)} {'EXACT' if check.exact(t) else 'HASH'}",flush=True)
