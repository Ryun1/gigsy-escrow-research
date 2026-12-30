from mk import run
from g3 import B as A
from g4 import B, E2
S1="(\\ test raw [(\\ p (case [#unListData raw] [p p])) (\\ s h t (case [test h] (case t [s s]) (\\ x x)))])"
P=dict(
 h1={**B,"SEARCH":S1},
 h2={**B,"T":"[open (\\ r res (case [#equalsData own r] false (case res [open (\\ _ money _ [search [#equalsData {EXP}] {OUTS} {TAIL}])])))]"},
 h3={**B,"MAIN":"(case [#dropList 6 txr] (\\ range g (case g [search [#equalsData poster] ])))"} if 0 else {**B,"DEFS":"search {SEARCH} open {OPEN} first [open (\\ a _ a)]"},
)
if __name__=="__main__": run(P)
