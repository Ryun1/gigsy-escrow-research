from m import *
import itertools
"""Tune the exact form of 217: which marker, eq argument order, let order, function param order (padding), to drop below 224 bytes."""
sys.path.insert(0,'candidates/lead-b')
F0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"; ADA="[#lookupCoin $ $]"
FIND="(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)) (case t [s s])] (case c [f1 h] v)))])"
E_="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"; O_="(case ins (\\ _ #tailList))"
R=[]
W=f"(case (case tag {O_} {E_}) (case fields [find (\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))] purpose))"
SG="(case signers [find (\\ x x) [f0 datum] true])"
forms={
 "list":f"(case [#unConstrData [f0 {W}]] (\\ q (case q #headList #listData)))",
 "drop":f"(case (case [#unConstrData [f0 {W}]] #dropList) (\\ h _ h) red)",
 "tagf":None}
for fn,A in forms.items():
  if not A: continue
  for sw,pos,ordr in itertools.product((0,1),range(5),((0,1),(1,0))):
    hot=[("f0",F0),("f1",F1)]; hot=[hot[i] for i in ordr]+[("find",FIND)]
    eq=f"[#equalsData {A} {SG}]" if not sw else f"[#equalsData {SG} {A}]"
    final=f"(case {eq} unit)"
    ins_="datum [f0 [f1 purpose]] "; fu="funded [#lessThanEqualsInteger [ada [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]] "
    if pos<4: hot.insert(pos,("ada",ADA)); inner=f"(let ({ins_}{fu}) {final})"
    else: inner=f"(let (ada {ADA} {ins_}{fu}) {final})"
    s=f"(\\ ctx (let ({' '.join(a+' '+b for a,b in hot)}) (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers {inner}))))))))))))))"
    n=f"xg-{fn}-{sw}{pos}{ordr[0]}"; r=m(n,s,verbose=False,save=False)
    if r: R.append((r[0],r[1],round(r[2]),r[3],n,s))
R.sort()
for x in R[:5]: print(x[:5])
Path("candidates/q10-nil/exact217-best.src").write_text(R[0][5]+"\n")
