from mk import run
from g8 import B
P=dict(
 # w named late, extra left pending on an identity
 y1={**B,"BODY":B["BODY"].replace("(\\ w extra {AWARD})","(\\ w {AWARD})"),"AWARD":"(case {EQ} (case rest error (\\ x x)))"},
 # dispatch on the fields, both tags checked by case
 y2={**B,"BODY":"(case [#unConstrData red] (\\ tag fields (case fields (\\ w extra {AWARD}) {REFUND})))","REFUND":"(case {LE} tag)","AWARD":"(case {EQ} (case rest error (case tag extra)))"},
 # payment number from the redeemer's tag; the credential's tag by case
 y3={**B,"BODY":"(case [#unConstrData red] (\\ tag fields (case fields (\\ w extra {AWARD}) {REFUND})))","REFUND":"(case {LE} tag)","EXP":B["EXP"].replace("kt","tag"),"EQ":B["EQ"].replace("(\\ kt [search [#equalsData {EXP}] {OUTS}])","(\\ kt (case kt [search [#equalsData {EXP}] {OUTS}]))")},
 # the checks as arguments; answer false, one branch at the end
 y4={**B,"FINAL":"(case {BODY} unit)","AWARD":"(case rest error (case extra error {EQ}))","REFUND":"(case fields error {LE})"},
)
if __name__=="__main__": run(P)
