# writes the layouts; shared pieces are spelled once
from pathlib import Path
D=Path(__file__).parent
J="(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))"
def S(test,hit): return f"(\\ T raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case {test} (case t [s s]) {hit}))]))"
ST=S("[T h]","#headList"); SK=S("[#equalsData T h]","#headList")
OUTS="(case tx (\\ _ #headList))"
def pay(w,val,nd="[#constrData tag e]",k="kt"): return f"[#constrData {k} [#mkCons {w} [#mkCons {val} [#mkCons {nd} nn]]]]"
VAL="[J (\\ _ #headList) [S [J (\\ r res (case [#equalsData r ref] false (constr 1 res)))] ins]]"
def head(body,s=ST,j=J,o="[J [J",c="]]"):
    return f"""(let (J {j} S {s})
 [J [J (\\ ins tx q (case q (\\ red i (case i [J (\\ ref d _ (case d [J [J (\\ C dl e _
  (case [#dropList 6 tx] [J [J (\\ ext nn _ L
   {body})]]))]]))]))))]])"""
def cond(w,ret): return f"(\\ _ [J (\\ s _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] {ret}))])"
R=cond(0,"tag")
def core(A,R,sig): return f"(case [(case [#unMapData (case L [S {sig}])] (\\ _ (case [#unConstrData red] (\\ tag fs (case fs {A} {R}))))) ext] error unit)"
def aw(val,p,pre="[J ",post="]",w="[#headList fs]"):
    return f"{pre}(\\ c _ (case [#equalsData C (case [#unConstrData c] (\\ kt [S {p} {OUTS}]))] #chooseList)){post}"
# 1: whole-equality walker for signers and outputs, the counter's first-field walker for the inputs
V1="[(\\ z [z z]) (\\ z l (case l [J (\\ r res (case [#equalsData r ref] [z z] (\\ _ [J (\\ _ #headList) [#headList res]])))])) [#unListData ins]]"
out={}
out["l1"]=head(core(aw(0,pay("[#headList fs]",V1)),R,"C"),SK)
# 2: a hit gives the element back
VH="[J (\\ _ #headList) [J (\\ _ #headList) [S [J (\\ r _ [#equalsData r ref])] ins]]]"
A2="[J (\\ c _ (case [#unConstrData c] (\\ kt ks (case [me [#headList ks]] (case [#equalsData C [S [#equalsData "+pay("[#headList fs]",VH)+"] "+OUTS+"]] #chooseList)))))]"
out["l2"]=head("(case L (\\ sg rs [(\\ me (case [(case [#unMapData [#headList rs]] (\\ _ (case [#unConstrData red] (\\ tag fs (case fs "+A2+" "+R+"))))) ext] error unit)) [#equalsData [S [#equalsData C] sg]]]))",S("[T h]","h"))
# 3: first-field walker for inputs and outputs (a hit gets the fields left and the way on), signers by themselves
W="(\\ key H [(\\ z [z z]) (\\ z l (case l [J (\\ a r (case [#equalsData a key] [z z] [H r [z z]]))]))])"
SIG="(case [#unListData sg] [(\\ p [p p]) (\\ s h t (case [#equalsData h C] (case t [s s]) #headList))])"
A3="(\\ w rest rs _ [J (\\ c _ (case [#unConstrData c] (\\ kt ks (case kt (case [#equalsData C [#headList ks]] [S ref (\\ res _ _ [S w (\\ r on (case [#equalsData [#listData r] [#listData [#mkCons [J (\\ _ #headList) [#headList res]] [#mkCons [#constrData tag e] nn]]]] on (\\ _ [#chooseList rest rs ext]))) [#unListData "+OUTS+"]]) [#unListData ins]]))))) w])"
out["l3"]=head("(case [(case [#unMapData (case L (\\ sg "+SIG+"))] (\\ _ (case [#unConstrData red] (\\ tag fs (case fs "+A3+" "+R+"))))) ext] error unit)",W)
# 4: the tag decides, the fields wait
A4="(\\ fs (case fs "+aw(0,"[#equalsData "+pay("[#headList fs]",VAL)+"]")+"))"
R4="(\\ fs _ [J (\\ s _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] fs))])"
out["l4"]=head(f"(case [(case [#unMapData (case L [S [#equalsData C]])] (\\ _ (case [#unConstrData red] (\\ tag (case tag {A4} {R4}))))) ext] error unit)")
# 5: the award runs inside the own input's test; its [] picks the hit
A5="[J (\\ c _ rest rs _ [(\\ _ nil) [S [J (\\ r res (case [#equalsData r ref] false (case [#equalsData C (case [#unConstrData c] (\\ kt [S [#equalsData "+pay("[#headList fs]","[J (\\ _ #headList) [#headList res]]")+"] "+OUTS+"]))] [#chooseList rest rs tag])))] ins tx]])]"
out["l5"]=head(core(A5,R,"[#equalsData C]"))
A5b=A5.replace("(\\ _ nil)","(\\ _ e)")
out["l5b"]=head(core(A5b,R,"[#equalsData C]"))
# 6: the opener gives the tag when there are no fields; UNSAFE: the award's tag isn't proved
J6="(\\ k x (case [#unConstrData x] (\\ t f (case f k t))))"
A6="(\\ w rest [J (\\ c _ (case [#equalsData C (case [#unConstrData c] (\\ kt [S [#equalsData "+pay("w",VAL,"[#constrData kt e]")+"] "+OUTS+"]))] (constr 0 rest))) w])"
out["UNSAFE-l6"]=head(f"(case [(case [#unMapData (case L [S [#equalsData C]])] (\\ _ (case [J {A6} red] #chooseList {cond(0,'e')}))) ext] error unit)",ST,J6)
# 7: the winner named, not read again
A7="(\\ w "+aw(0,"[#equalsData "+pay("w",VAL)+"]")[:-1]+" w])"
out["l7"]=head(core(A7,R,"[#equalsData C]"))
for n,s in out.items(): (D/f"{n}.src").write_text(s+"\n")
