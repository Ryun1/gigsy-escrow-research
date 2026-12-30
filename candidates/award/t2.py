from v import *
O=DEF["payout"]
Y="[#equalsData [(\\ _ [f0 [f0 addr]]) PAYOUT]]"; LE="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
best("dispatch on field count",A="(\\ addr end (case end error (case tag "+Y+")))",R="(\\ _ (case tag error "+LE+"))",fin="(case [(case fields A R) SIG] unit)")
best("rebuild redeemer in search",payout="(case OUTS [find (\\ x x) (\\ o (case [funded VAL(o)] datum [#constrData tag [#mkCons [f0 o] nil]])) red])",A="[#equalsData [f0 [f0 [f0 PAYOUT]]]]")
best("signer as let",lets=DEF["lets"]+" signer "+DEF["sig"],fin="(case (case tag A R) unit)",A="(case fields (\\ addr end (case end error [#equalsData [(\\ _ [f0 [f0 addr]]) PAYOUT] signer])))",R="(case fields error "+LE+")")
best("own as let",lets="datum [f0 [f1 purpose]] own OWN",payout="(case OUTS [find (\\ x x) (\\ o (case [#lessThanEqualsInteger VAL([f1 own]) VAL(o)] datum [f0 o])) addr])")
best("credential rebuilt from signer",A="(\\ c (case fields (\\ addr end (case end error [#equalsData [(\\ _ [f0 addr]) PAYOUT] [#constrData 0 [#mkCons c nil]]]))))")
best("range not named",sig="(case [#dropList 8 ins] [find (\\ x x) (\\ x x) [f0 datum]])",R=DEF["R"].replace("range","[#headList [#dropList 7 ins]]"))
H=[("f0",F0),("f1",F1),("lv","(\\ o (case [#headList [#unMapData [f1 o]]] (\\ _ m (case [#headList [#unMapData m]] (\\ _ #unIData)))))"),("find",None)]
import v
def nov(s,lov):
    s=val(s,1); return s.replace("[lov ","[lv ")
v_val=v.val; v.val=lambda s,l: (nov(s,l) if "lv (\\ o" in s else v_val(s,l))
best("lovelace by map and pair case",helpers=H)
v.val=v_val
H=[("f0",F0),("f1",F1),("ada","[#lookupCoin $ $]"),("find",None),("fff","(\\ x [f0 [f0 [f0 x]]])")]
best("triple first-field helper",save="fff",helpers=H,own="(case ins [find (\\ i [fff [f1 i]]) f0 [f0 purpose]])",A="(case fields (\\ addr end (case end error [#equalsData [fff PAYOUT]])))",R=DEF["R"].replace("[f0 [f0 [f0 range]]]","[fff range]"))
