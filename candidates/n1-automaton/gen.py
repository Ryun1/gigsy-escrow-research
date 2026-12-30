import pathlib
D=pathlib.Path('/Users/xxxx/auto-research/gigsy-escrow-research/candidates/n1-automaton')
F0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"
F1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
ADA="[#lookupCoin $ $]"
CHK="(case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z)"
REC="(case t [s s])"
def find(miss,hit): return f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {miss}) {REC}] {hit}))])"
OUTS="(case ins (\\ _ #tailList))"
EARLY="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
K="(\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))"
def prog(fnd,body,lets="datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [find f0 [f0 purpose] INC])]]]]",inc="false",early_find=True):
    a=f"(\\ ctx (let (f0 {F0} f1 {F1} "+(f"find {fnd} " if early_find else "")+f"ada {ADA})\n"
    a+=" (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil\n (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers\n"
    a+=f" (let ({lets.replace('INC',inc)})\n  {body}))))))))))))))))"
    # balance
    n=a.count('(')-a.count(')'); 
    return a+')'*n if n>0 else a[:n] if n<0 else a
AW=f"(case (case tag {OUTS} {EARLY}) (case fields [find {K}] purpose))"
def w(n,s): (D/n).write_text(s+"\n")
base=find(f"(case c {CHK} z)","(case c [f1 h] v)")
w("base.src",prog(base,f"(case [#equalsData [f0 [f0 {AW}]] (case signers [find (\\ x x) [f0 datum] true])] unit)"))
# V1: the self-award answer is the flag of the signature search, which then returns unit itself
v1=find(f"(case c z z {CHK})","(case c unit v [f1 h])")
w("V1-flag3.src",prog(v1,f"(case signers [find (\\ x x) [f0 datum] [#equalsData [f0 [f0 {AW}]] [f0 datum]]])",inc="(constr 2)"))
L="datum [f0 [f1 purpose]] creator [f0 datum] funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [find f0 [f0 purpose] INC])]]]]"
w("V1b-flag3-let.src",prog(v1,f"(case signers [find (\\ x x) creator [#equalsData [f0 [f0 {AW}]] creator]])",lets=L,inc="(constr 2)"))
# V2: state loop; a paid output re-enters the same loop on the signers
SIG="(case signers (\\ r _ (case [#unListData r] [s s (\\ x x) creator (constr 2)])))"
v2=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w k v c])) (\\ s k v c h t (case [#equalsData [k h] v] [(\\ z (case c {CHK} z z)) (case t [s s k v c])] (case c [f1 h] (case [#equalsData [f0 [f0 v]] creator] {SIG}) unit)))])"
L2=f"creator [f0 [f0 [f1 purpose]]] find {v2} funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]]"
E2=EARLY.replace("[f1 datum]","[f1 [f0 [f1 purpose]]]")
w("V2-reenter.src",prog("",f"(case (case tag {OUTS} {E2}) (case fields [find {K.replace('datum','ctx')}] (case signers [find (\\ x x) creator (constr 2)])))",lets=L2,early_find=False))
# V6: the input search's hit runs the signature search in the same loop and still returns its own output
SIG6="(case signers (\\ r _ (case [#unListData r] [s s (\\ x x) creator nil])))"
v6=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w k v c])) (\\ s k v c h t (case [#equalsData [k h] v] [(\\ z (case c {CHK} z)) (case t [s s k v c])] (case c [(\\ _ [f1 h]) {SIG6}] v)))])"
L6=f"creator [f0 [f0 [f1 purpose]]] find {v6} funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]]"
w("V6-inputs-then-signers.src",prog("",f"(case [#equalsData [f0 [f0 (case (case tag {OUTS} {E2}) (case fields [find {K.replace('datum','ctx')}] purpose))]] [(\\ _ creator) funded]] unit)",lets=L6,early_find=False))
for x in D.glob("V*.src"): 
    if x.name!="V6-inputs-then-signers.src": x.unlink()
FLD=lambda body: f"(case fields (\\ win e (case e error {body})) "
# V1: outputs, inputs, signers as job numbers; signers' job number is chosen by the self-award equality (false -> 0 -> unit)
v1=find(f"(case c z z {CHK})","(case c unit v [f1 h])")
AW1=f"(case (case tag {OUTS} {EARLY}) {FLD('[find '+K+' win (constr 1)]')} purpose))"
w("V1-flag3.src",prog(v1,f"(case signers [find (\\ x x) [f0 datum] [#equalsData [f0 [f0 {AW1}]] [f0 datum]]])",inc="(constr 2)"))
# V1c: self-award refused inside the flag argument, flag stays two-way
w("V1c-forced-flag.src",prog(base,f"[(\\ _ unit) (case signers [find (\\ x x) [f0 datum] (case [#equalsData [f0 [f0 {AW}]] [f0 datum]] true)])]"))
# V1d: hit returns the flag; signature answer is the flag itself
# V2: state loop, job numbers, paid output re-enters on signers
SIG="(case signers (\\ r _ (case [#unListData r] [s s (\\ x x) creator (constr 2)])))"
v2=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w k v c])) (\\ s k v c h t (case [#equalsData [k h] v] [(\\ z (case c {CHK} z z)) (case t [s s k v c])] (case c [f1 h] (case [#equalsData [f0 [f0 v]] creator] {SIG}) unit)))])"
L2=f"creator [f0 [f0 [f1 purpose]]] find {v2} funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [find f0 [f0 purpose] (constr 0)])]]]]"
w("V2-reenter.src",prog("",f"(case (case tag {OUTS} {E2}) {FLD('[find '+K.replace('datum','ctx')+' win (constr 1)]')} (case signers [find (\\ x x) creator (constr 2)])))",lets=L2,early_find=False))
# V5: step function per list, one walker; signers step reached from the output step
W="(\\ g raw _ (case [#unListData raw] [g g]))"
S_IN=f"(\\ s h t (case [#equalsData [f0 h] [f0 purpose]] [(\\ z {CHK}) {REC}] [f1 h]))"
S_SIG=f"(\\ s h t (case [#equalsData h [f0 datum]] {REC} unit))"
S_OUT=f"(\\ s o t (case [#equalsData {K[5:-1].strip()} v] {REC} (case [#equalsData [f0 [f0 v]] [f0 datum]] sig)))"
L5=f"datum [f0 [f1 purpose]] walk {W} funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [walk {S_IN}])]]]] sig (case signers [walk {S_SIG}])"
w("V5-steps.src",prog("",f"(case (case tag {OUTS} {EARLY}) (case fields (\\ v e (case e error [walk {S_OUT}])) sig))",lets=L5,early_find=False))
# V7: product automaton: one loop over outputs (os) and signers (ss); state = job for each
P=f"(\\ s os ss (case ss (\\ h t (case [#equalsData h [f0 datum]] [s s os t] (case os (\\ o u (case [#equalsData {K[5:-1].strip()} v] [s s u ss] unit)))))))"
L7=f"datum [f0 [f1 purpose]] walk {W} funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [walk {S_IN}])]]]] two {P}"
w("V7-product.src",prog("",f"(case signers (\\ r _ (case (case tag {OUTS} {EARLY}) (case fields (\\ v e (case e error (\\ q _ (case [#equalsData [f0 [f0 v]] [f0 datum]] [two two [#unListData q] [#unListData r]])))) error))))",lets=L7.replace(' two '+P,''),early_find=False).replace("[two two",f"[(\\ s [s s]) {P}"))
(D/"V1-flag3.src").unlink(missing_ok=True)
# V4: walker over the tx field list by offset; each field has its own step function, signers and outputs both start from ins
G="(\\ n g (case [#dropList n ins] (\\ raw _ (case [#unListData raw] [g g]))))"
S_OUT4=S_OUT.replace("(case [#equalsData [f0 [f0 v]] [f0 datum]] sig)","v")
SIG4=f"(\\ s h t (case [#equalsData h [f0 datum]] {REC} h))"
L4=f"datum [f0 [f1 purpose]] at {G} funded [#lessThanEqualsInteger [ada [#unValueData [f1 [at 0 {S_IN}]]]]]"
E4=EARLY.replace("range","(case [#dropList 7 ins] (\\ r _ r))")
b=f"(case [#equalsData [f0 [f0 (case fields (\\ v e (case tag (case e error [at 2 {S_OUT4}]))) (case tag error (case {E4} purpose)))]] [at 8 {SIG4}]] unit)"
s=prog("",b,lets=L4,early_find=False).replace("(case [#dropList 7 ins] (\\ range signers\n","").rstrip()[:-2]
w("V4-field-offsets.src",s)
# V8: re-entry with only the step swapped: outputs hit starts the signers step through the walker, refund starts it directly (delayed)
sg=f"(\\ _ (case signers [walk {S_SIG}]))"
L8=L5.replace(f"sig (case signers [walk {S_SIG}])",f"sig {sg}")
w("V8-step-chain.src",prog("",f"(case (case tag {OUTS} {EARLY}) (case fields (\\ v e (case e error [walk {S_OUT.replace(' sig)',' [sig v])')}])) [sig ins]))",lets=L8,early_find=False))
