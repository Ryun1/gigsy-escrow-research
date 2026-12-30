"""x1 skeleton with replaceable parts; python n.py writes the variants"""
from pathlib import Path
H=Path(__file__).resolve().parent
B=dict(
OPEN="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))",
HIT="#headList",
STEP="(\\ s h t (case [test h] (case t [s s]) {HIT}))",
SEARCH="(\\ test raw (case [#unListData raw] [(\\ p [p p]) {STEP}]))",
DEFS="open {OPEN} first [open (\\ a _ a)] search {SEARCH}",
TOP="(let ({DEFS}) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ {MAIN})]]))]))))]])",
MAIN="(case [#dropList 6 txr] (\\ range g (case [#unMapData (case g [search [#equalsData poster]])] (\\ _ rest {FINAL}))))",
FINAL="(case {BODY} error unit)",
BODY="(case [#unConstrData red] (\\ tag fields {SEL}))",
SEL="(case fields (\\ w extra {AWARD}) {REFUND})",
LE="[#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]",
REFUND="(case {LE} tag)",
AWARD="(case {EQ} (case rest error extra))",
EQ="[#equalsData poster {KEY}]",
KEY="[[search [#equalsData {EXP}] {OUTS}] (case [#unConstrData [first w]] #dropList)]",
OUTS="(case txr (\\ _ #headList))",
EXP="[#constrData tag [#mkCons w [#mkCons {VAL} {K}]]]",
VAL="[open (\\ _ #headList) [search {T} ins]]",
T="[open (\\ r res (case [#equalsData r own] false (constr 1 res)))]",
K="[#unListData (data 82d87980d87a80)]",
)
def make(name,**kw):
    d={**B,**kw}; s="{TOP}"
    while "{" in s:
        for k,v in d.items(): s=s.replace("{"+k+"}",v)
    (H/f"{name}.src").write_text(s+"\n")
if __name__=="__main__":
    make("n1")
    make("n2",SEL="(case fields (\\ w {AWARD}) {REFUND})",AWARD="(case {EQ} (case rest error #nullList))")
    # tag proves itself in the payment, NoDatum = Constr tag extra, result is rest
    make("n3",AWARD="(case {EQ} rest)",K="[#mkCons [#constrData tag extra] [#unListData (data 81d87a80)]]")
