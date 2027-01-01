from gen_c import *
E={}
two=lambda k,end,first=None: prog("[J (\\ n _ _ r _ [(\\ S "+fin(f"[S {k} {OUTS}]")+") (case r W)])]", end=end)
K=f"(\\ v _ R _ (case R (\\ w (case [#equalsData w v] error (\\ y (case y {PICK}))))))"
Kv=f"(\\ v d R _ (case R (\\ w (case [#equalsData w v] error (\\ y (case y {PICK}))))))"
E["UNSAFE-c-second-S"]=two(K,None); E["UNSAFE-c-second-Sk"]=two(K,"k")
E["UNSAFE-c-second-k"]=prog("[J (\\ n _ _ r _ "+fin(f"[(case r W) {K} {OUTS}]")+")]", end="k")
# no address test for a second output, the pick on V in the hit of the loop
E["UNSAFE-c-second-Vpick"]=prog("[J (\\ n _ _ r _ "+fin(f"[(case r W) (\\ v R _ (case R (\\ w (case [#equalsData w v] error #headList)))) {OUTS}]").replace("#chooseList","#chooseList")+")]",end=None)
# first hit leaves R on the stack and goes on by [z z] (k2's way), end does the work, stack order untouched: a second one isn't noticed
for n,b in E.items(): open(f"d/{n}.src","w").write(b+"\n")
