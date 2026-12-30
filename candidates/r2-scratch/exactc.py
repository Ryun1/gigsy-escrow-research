"""Exact self-award by 'head or listData', over every helper order, lovelace-helper shape and equality order."""
import sys,itertools; sys.path[:0]=['lab','candidates/r2-scratch']
import uplc,cost
from pathlib import Path
F0="f0 (\\ x (case [#unConstrData x] (\\ _ #headList)))"
F1="f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
def FIND(par,swap): 
    E="[#equalsData v [k h]]" if swap else "[#equalsData [k h] v]"
    return "find (\\ "+par+" raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case "+E+" [(\\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)) (case t [s s])] (case c [f1 h] v)))])"
LOVS={'ada':("ada [#lookupCoin $ $]",lambda x:f"[ada [#unValueData [f1 {x}]]]","[ada [#unValueData [f1 OWN]]]"),
 'lov':("lov (\\ x [#lookupCoin $ $ [#unValueData [f1 x]]])",lambda x:f"[lov {x}]","[lov OWN]"),
 'lovp':("lov [(\\ g (\\ x [g [#unValueData [f1 x]]])) [#lookupCoin $ $]]",lambda x:f"[lov {x}]","[lov OWN]")}
res=[]
for ln,(L,use,ownu) in LOVS.items():
  for perm in itertools.permutations(('f0','f1','L','F')):
    if perm.index('F')<max(perm.index('f0'),perm.index('f1')) : continue
    if ln!='ada' and perm.index('L')<perm.index('f1'): continue
    for swap,swf,dl in itertools.product((0,1),(0,1),('datum-first','funded-first')):
      D=dict(f0=F0,f1=F1,L=L,F=FIND('k v c',swap))
      own=ownu.replace('OWN',"(case ins [find f0 [f0 purpose] false])")
      X="(case (case tag (case ins (\\ _ #tailList)) [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]) (case fields [find (\\ o (case [funded "+use('o')+"] datum [f0 o]))] purpose))"
      A="(case [#unConstrData [f0 "+X+"]] (\\ kind (case kind #headList #listData)))"; S="(case signers [find (\\ x x) [f0 datum] true])"
      ls="datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger "+own+"]" if dl=='datum-first' else "funded [#lessThanEqualsInteger "+own+"] datum [f0 [f1 purpose]]"
      s="(\\ ctx (let ("+" ".join(D[p] for p in perm)+") (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers (let ("+ls+") (case [#equalsData "+(S+" "+A if swf else A+" "+S)+"] unit"
      s+=")"*(s.count("(")-s.count(")"))
      r=cost.score(uplc.parse(s)); res.append((r['award'],r['bytes'],r['bits'],r['steps'],ln,perm,swap,swf,dl,s))
res.sort(key=lambda x:x[:4])
for r in res[:12]: print(*r[:9])
Path('candidates/r2-scratch/exact-list-best.src').write_text(res[0][-1]+"\n")
