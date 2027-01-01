import sys
def build(n2=0,red=0,info=0,loop=0):
    N="n" if not n2 else "[#headList f2]"; A="[#headList f3]" if not n2 else "(case f2 (\\ _ #headList))"
    T=f"(case [#equalsData a maker] false [#lessThanEqualsInteger [#unIData {A}] [#lookupCoin [#unBData p] [#unBData {N}] [#unValueData [#headList v]]]])"
    RM="[#unMapData [#headList [#dropList 8 t]]]"
    tr=2 if info else 3
    if loop: tr+=1
    if red: hit="(\\ "+"_ "*(tr-1)+f"[(case {RM} (\\ _ #chooseList)) unit])"
    else: hit="(\\ "+"_ "*tr+"unit)"
    OUT="[#unListData (case t (\\ _ #headList))]"
    if loop==0: LOOP=f"[(\\ s (case {OUT} [s s])) (\\ s [o (\\ a v r (case {T} (case r [s s]) {hit}))])]"
    else: LOOP=f"[(\\ s [s s {OUT}]) (\\ s l (case l [o (\\ a v (case {T} [s s] {hit}))]))]"
    if not red: LOOP=f"(case [#tailList {RM}] error {LOOP})"
    B=f"(case f1 (\\ p f2 (case f2 (\\ n f3 {LOOP}))))" if not n2 else f"(case f1 (\\ p f2 {LOOP}))"
    CH="[o [o [o (\\ maker f1 "+B+")]]"
    ch=f"(case [#tailList r] {CH}])" if not info else f"{CH} (case r (\\ _ #headList))]"
    return f"[(\\ o [o [o (\\ _ t r {ch})]]) (\\ k x (case (case [#unConstrData x] #dropList) k))]"
if __name__=="__main__":
    for i in range(16):
        k=(i&1,i>>1&1,i>>2&1,i>>3&1); open("b"+"".join(map(str,k))+".src","w").write(build(*k)+"\n")
