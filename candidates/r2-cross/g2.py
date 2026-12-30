from mk import run
from g1 import B
B={**B,"K":"[#unListData (data 82d87980d87a80)]"}
C={**B,"OUTS":"(case txr (\\ _ #headList))","PAY":B["PAY"].replace("[#headList [#tailList txr]]","{OUTS}")}
D={**C,"NOTME":"[#equalsData poster [#headList (case [#unConstrData [first w]] #dropList)]]"}
E={**D,"BODY":"(case (case [#unConstrData red] (\\ tag fields (case fields (\\ w {AWARD}) {REFUND}))) error unit)","PAY":D["PAY"].replace(" extra ins"," #nullList ins")}
F={**E,"TOP":E["TOP"].replace(" first [open (\\ a _ a)]",""),"REFUND":"(case tag error [open [open [open (\\ t _ _ _ [#lessThanInteger [#unIData [#headList dl]] [#unIData t]])]] range])",
 "AWARD":"(case [#tailList [#unMapData [#headList rr]]] error [open (\\ c _ (case {NOTME} {PAY})) w])","NOTME":"[#equalsData poster [#headList (case [#unConstrData c] #dropList)]]"}
G={**F,"AWARD":"(case [#tailList [#unMapData [#headList rr]]] error (case {NOTME} {PAY}))","NOTME":"[#equalsData poster [#headList (case [#unConstrData [open (\\ c _ c) w]] #dropList)]]"}
if __name__=="__main__": run(dict(c1=C,c2=D,c3=E,c4=F,c5=G))
