from mk import run
from g3 import B as A, D2, D4
from g4 import B, E2
F1={**B,"DEFS":D4["DEFS"],"REFUND":D4["REFUND"],"BODY":"(case (case [#unConstrData red] (\\ tag fields (case fields [open (\\ c _ {AWARD})] {REFUND}))) error unit)",
 "NOTME":"[#equalsData poster (case [#unConstrData c] (\\ kt (case kt #headList)))]","EXP":D4["EXP"]}
F2={**F1,"NOTME":D4["NOTME"]}
P=dict(f1=F1,f2=F2)
if __name__=="__main__": run(P)
