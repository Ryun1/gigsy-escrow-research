from gen import *
best('base')
c={'c':r"(\ i [f0 [f0 [f1 i]]])"}
noD="(let (funded [#lessThanEqualsInteger OWNV]) INNER)"
C=dict(c,CRED='c',CREATOR='[c purpose]',DEADLINE='[f1 [f0 [f1 purpose]]]',MARK='tx',LETS=noD)
best('c-two-jobs',C)
best('c-m7',dict(C,PAIDK=r"[f0 [f0 [f0 FOUT]]]"))
best('m7',dict(PAIDK=r"[f0 [f0 [f0 FOUT]]]"))
lov=dict(ada=r"(\ o [#lookupCoin $ $ [#unValueData [f1 o]]])",OWNV='[ada [f1 OWN]]',OUTV='[ada o]')
best('lov',lov)
best('c-lov',dict(C,**lov))
h=dict(h=r"(\ x [f0 [f0 x]])",CRED=r"(\ i [h [f1 i]])",CREATOR="[h [f1 purpose]]",DEADLINE='[f1 [f0 [f1 purpose]]]',MARK='tx',LETS=noD,PAIDK=r"[(\ _ [h addr]) FOUT]",LATE="[#lessThanEqualsInteger [#unIData [h [f0 range]]] [#unIData DEADLINE]]")
best('h',h); best('h-m7',dict(h,PAIDK="[h [f0 FOUT]]"))
best('disp-by-fields',dict(DISP=r"(case fields (\ addr end (case end error (case tag [#equalsData PAIDK]))) (\ _ (case tag error LATE)))"))
best('ctx-f0f1',dict(BODY=r"""(case (case (case [#unConstrData ctx] #dropList) (\ _ #tailList)) (\ purpose _
 (case [#unConstrData [f1 ctx]] (\ tag fields (case [#unConstrData [f0 ctx]] (\ _ ins (case [#dropList 7 ins] (\ range signers LETS))))))))"""))
