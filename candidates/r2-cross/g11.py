"""Second session, by hand: leftover fields by nullList, start time by nested open, and one path for winner's credential and start time."""
from mk import run
from g8 import B
from g10 import Y
nl=lambda p:{**p,"BODY":p["BODY"].replace("(\\ w extra {AWARD})","(\\ w {AWARD})"),"AWARD":"(case {EQ} (case rest error #nullList))"}
NF=dict(DEFS="open {OPEN} search {SEARCH}",REFUND="[open [open [open (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] tag))]] range]")
P=dict(
 z1=nl(B), z2=nl(Y),
 # no first: the credential by an opener of its own, the start by three openers
 z3={**nl(Y),**NF,"EQ":Y["EQ"].replace("[first w]","[open (\\ a _ a) w]")},
 # range fetched by the refund itself, signers by dropList 7
 z4={**Y,"MAIN":"(case [#unMapData (case [#dropList 7 txr] [search [#equalsData poster]])] (\\ _ rest {FINAL}))","REFUND":Y["REFUND"].replace("{LE}",B["LE"].replace("range","[#headList [#dropList 6 txr]]"))},
 # one more opener for "open twice"
 z5={**nl(Y),"DEFS":B["DEFS"]+" two (\\ k [open [open k]])","TOP":B["TOP"].replace("[open [open (\\ ins","[two (\\ ins").replace("(\\ poster dl _ _ {MAIN})]]","(\\ poster dl _ _ {MAIN})]").replace("[open [open (\\ poster","[two (\\ poster").replace("{FINALX}","")},
)
def fix(s): return s
P["z5"]["TOP"]="(let ({DEFS}) [two (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [two (\\ poster dl _ _ {MAIN})]))]))))])"
if __name__=="__main__": run(P)
