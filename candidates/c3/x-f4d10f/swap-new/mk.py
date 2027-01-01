import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent))
from pathlib import Path
O="(\\ k x (case (case [#unConstrData x] #dropList) k))"
E0="(case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList))"
def prog(fields="two",at="h"):
    A="(case h %s)"%E0 if at=="h" else "[#headList h]"
    V="(case v %s)"%E0 if at=="v" else "[#headList v]"
    if fields=="two": T=f"(case f (\\ p g (case g (\\ n h [#lessThanEqualsInteger [#unIData {A}] [#lookupCoin [#unBData p] [#unBData n] [#unValueData {V}]]]))))"
    else: T=f"(case f (\\ p g [#lessThanEqualsInteger [#unIData (case g (\\ _ #headList))] [#lookupCoin [#unBData p] [#unBData {'(case g %s)'%E0 if at=='g' else '[#headList g]'}] [#unValueData {V}]]]))"
    return f"[(\\ o [o [o (\\ _ t i (case [#tailList i] [o [o [o (\\ m f _ _ _ [(\\ s (case [#unListData (case t (\\ _ #headList))] [s s])) (\\ s [o (\\ a v r (case (case [#equalsData a m] false {T}) (case r [s s]) unit))])])]]]))]]) {O}]"
H=Path(__file__).parent
for n,a in dict(n1h=("two","h"),n1v=("two","v"),n2v=("one","v"),n2g=("one","g")).items(): (H/f"{n}.src").write_text(prog(*a)+"\n")
