# shop and swap: loop skeletons with the same tests. Each skeleton is a function of the test and the constants around it.
import pathlib
O="(\\ k x (case (case [#unConstrData x] #dropList) k))"
OS="(\\ k x [(case (case [#unConstrData x] #dropList) k) k])"      # hands the action itself on as third argument: free recursion
OUTS="[#unListData (case t (\\ _ #headList))]"
G="(case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList))"
EQ="[#equalsData a m]"
LE={"shop":f"[#lessThanEqualsInteger [#unIData [#headList f]] [#lookupCoin $ $ [#unValueData (case v {G})]]]",
    "swap":f"(case f (\\ p g [#lessThanEqualsInteger [#unIData (case g (\\ _ #headList))] [#lookupCoin [#unBData p] [#unBData [#headList g]] [#unValueData (case v {G})]]]))"}
def main(o,loop,k="_ t i",ig="_ _ _"): return f"[(\\ o [o [o (\\ {k} (case [#tailList i] [o [o [o (\\ m f {ig} {loop})]]]))]]) {o}]"
for n,le in LE.items():
    V={}
    V["base"]=main(O,f"[(\\ s [(case {OUTS} s) s]) [o (\\ a v r s (case (case {EQ} false {le}) [(case r s) s] unit))]]")
    # m: "try the rest" is one function, used by both misses and by the start
    M="(\\ r s [(case r s) s])"
    V["m"]=main(O,f"[(\\ n [n {OUTS} [o (\\ a v (case {EQ} n (case {le} n (\\ _ _ unit))))]]) {M}]")
    # self: the opener hands its action on
    V["self"]=main(OS,f"(case {OUTS} [o (\\ a v k r (case (case {EQ} false {le}) (case r [o k]) unit))])","_ t _ i"," ".join("_"*7))
    # junk left on the stack, the hit eats it
    V["late"]=main(O,f"[(\\ s [(case {OUTS} s) s]) [o (\\ a v r s (case (case {EQ} false {le}) [(case r s) s] (\\ _ _ _ unit)))]]",ig="")
    for k,s in V.items(): pathlib.Path(f"{n}-{k}.src").write_text(s+"\n")
# The counter's search (7,775): the rest of the list stays on the stack. One case left on the list, so its end is an error.
for n,le in LE.items():
    V={}
    T=f"(case {EQ} false {le})"
    V["z1"]=main(O,f"[(\\ z [z z {OUTS}]) (\\ z l (case l [o (\\ a v (case {T} [z z] (\\ _ unit)))]))]")            # one test, only a and v named
    V["z2"]=main(O,f"[(\\ z [z z {OUTS}]) (\\ z l (case l [o (\\ a (case {EQ} (\\ _ [z z]) (\\ v (case {le} [z z] (\\ _ unit)))))]))]")  # two misses, as in the counter
    V["z3"]=main(O,f"[(\\ z (case {OUTS} [z z])) (\\ z [o (\\ a v (case {T} (\\ r (case r [z z])) (\\ _ unit)))])]")
    V["z4"]=main(O,f"[(\\ z [z z {OUTS}]) (\\ z l (case l [o (\\ a (case {EQ} (\\ _ [z z]) (\\ v (case {le} [z z] (\\ _ _ unit)))))]))]",ig="_ _")
    for k,s in V.items(): pathlib.Path(f"{n}-{k}.src").write_text(s+"\n")
