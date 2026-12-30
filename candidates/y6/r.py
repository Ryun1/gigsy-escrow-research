"""the [None] list is read from the validity range (lower bound's closure is always True = Constr 1 []), NoDatum is Constr tag extra"""
from n import make
C=dict(DEFS="open {OPEN} search {SEARCH}",
 MAIN="(case [#dropList 6 txr] [open [open (\\ bnd closed _ g (case [#unMapData (case g [search [#equalsData poster]])] (\\ _ rest {FINAL})))]])",
 LE="[#lessThanEqualsInteger [#unIData (case [#unConstrData bnd] (\\ _ #headList))] [#unIData [#headList dl]]]",
 CRED="(case [#unConstrData w] (\\ _ #headList))",
 KEY="[[search [#equalsData {EXP}] {OUTS}] (case [#unConstrData {CRED}] #dropList)]",
 AWARD="(case {EQ} rest)",K="[#mkCons [#constrData tag extra] closed]")
KT=dict(SEL="(case tag (case fields (\\ w extra {AWARD})) {REFUND})",REFUND="(case {LE} fields)",
 KEY="(case [#unConstrData {CRED}] (\\ kt [search [#equalsData {EXP}] {OUTS}]))",
 EXP="[#constrData kt [#mkCons w [#mkCons {VAL} {K}]]]")
if __name__=="__main__":
    make("r1",**C)
    make("r2",**{**C,**KT})
