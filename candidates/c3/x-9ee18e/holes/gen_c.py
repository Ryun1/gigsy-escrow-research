MAP="[#unMapData [#headList [#dropList 8 T]]]"; PICK=f"(case {MAP} (\\ _ #chooseList))"; OUTS="[#unListData (case T (\\ _ #headList))]"
def prog(main, end="k", hit="(case V k)"):
    return ("[(\\ J [J [J (\\ ins T q [(\\ W [(case [#tailList q] W) "+main+" [#unListData ins]]) [J (\\ key V _ k [(\\ z [z z]) (\\ z l (case l [J (\\ a (case [#equalsData key a] (\\ _ [z z]) "+hit+"))]"+(" "+end if end else "")+"))])]])]]) (\\ k x (case [#unConstrData x] (\\ _ f (case f k))))]")
def fin(d): return f"(case [#subtractInteger [#unIData (case [#unConstrData {d}] (\\ _ #headList))] [#unIData n]] error unit)"
D={}
D["live"]=prog("[J (\\ n _ _ r _ [(\\ S "+fin(f"[S (\\ _ _ S) {OUTS}]")+") (case r W)])]", end=f"(case k (\\ w (case [#equalsData w (case V {PICK})] error #headList)))")
one=lambda k: prog("[J (\\ n _ _ r _ "+fin(f"[(case r W) {k} {OUTS}]")+")]", end=None)
D["UNSAFE-c-second-a"]=one(f"(\\ v _ R _ (case [#equalsData v (case R {PICK})] error (case R (\\ _ #headList))))")
D["UNSAFE-c-second-alone"]=one("(\\ v _ R _ (case R (\\ w (case [#equalsData w v] error #headList))))")
D["UNSAFE-c-second-b"]=one(f"(\\ v _ R _ (case R (\\ w (case [#equalsData w v] error (\\ y (case y {PICK}))))))")
# value dropped
D["UNSAFE-c-value"]=prog("[J (\\ n _ _ r _ [(\\ S "+fin(f"[S (\\ _ _ S) {OUTS}]")+") (case r W)])]", end=f"(case k (\\ _ y (case y {PICK})))")
D["UNSAFE-c-value-alone"]=prog("[J (\\ n _ _ r _ [(\\ S "+fin(f"[S (\\ _ _ S) {OUTS}]")+") (case r W)])]", end="(case k (\\ _ #headList))")
if __name__=="__main__":
    for n,b in D.items(): open(f"d/{n}.src","w").write(b+"\n")
