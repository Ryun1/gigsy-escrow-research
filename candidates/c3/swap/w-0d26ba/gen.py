"""writes the hand layouts as .src; usage: gen.py"""
L="(case [#equalsData a maker] false [#lessThanEqualsInteger [#unIData [#headList f3]] [#lookupCoin [#unBData p] [#unBData n] [#unValueData [#headList v]]]])"
O="(\\ k x (case (case [#unConstrData x] #dropList) k))"
OUT="[#unListData [#headList [#tailList t]]]"
RED="[#tailList [#unMapData [#headList [#dropList 8 t]]]]"
def main(loop,o=O,top="[o [o (\\ _ t r BODY)]]",chain="[o [o [o K3]]]",k3="(\\ maker f1 (case f1 (\\ p f2 (case f2 (\\ n f3 (case RED error LOOP))))))"):
    b=top.replace("BODY","(case [#tailList r] "+chain.replace("K3",k3)+")").replace("LOOP",loop)
    s=f"[(\\ o {b}) {o}]"
    for a,c in (("OUT",OUT),("RED",RED),("TEST",L)): s=s.replace(a,c)
    return s
W={}
W["a2"]=main("[(\\ s (case OUT [s s])) (\\ s [o (\\ a v r (case TEST (case r [s s]) (\\ _ _ _ unit)))])]")
W["a2b"]=main("[(\\ s [(case OUT s) s]) [o (\\ a v r s (case TEST [(case r s) s] (\\ _ _ _ unit)))]]")
# the opener hands its own k on, after the fields
W["a3"]=main("(case OUT [o (\\ a v k r (case TEST (case r [o k]) (\\ _ _ _ _ _ _ unit)))])",o="(\\ k x [(case (case [#unConstrData x] #dropList) k) k])",top="[o [o (\\ _ t _ _ r BODY)]]")
# ..before the fields
W["a4"]=main("(case OUT [o (\\ k a v r (case TEST (case r [o k]) (\\ _ _ _ unit)))])",o="(\\ k x (case (case [#unConstrData x] #dropList) [k k]))",top="[o (\\ _ [o (\\ _ _ t r BODY)])]",chain="[o (\\ _ [o (\\ _ [o K3])])]",k3="(\\ _ maker f1 (case f1 (\\ p f2 (case f2 (\\ n f3 (case RED error LOOP))))))")
for n,s in W.items(): open(n+".src","w").write(s+"\n")
