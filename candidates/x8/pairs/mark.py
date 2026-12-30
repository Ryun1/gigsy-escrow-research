"""Writes the marked programs: [100j R] region j, [2000 K] a part kept inside it."""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parents[2]; sys.path[:0]=[str(H.parent),str(R/"lab")]
import tok, uplc
B={"s":(R/"candidates/x0/base-11038.src").read_text(),"c":(R/"candidates/y0/mix/h/c10.src").read_text()}
def rep(s,*ps):
    for a,b in ps: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
J=[("(\\ range g (case [(case [#unMapData","(\\ range g [1001 (case [[2000 (case [#unMapData"),("range] error unit)","] range] error unit)]")]
EQs="(case [#equalsData (case [#unConstrData (case"
S={}
S["a-s"]=rep(B["s"],*J,("(case fields (\\ w (case [#equalsData (case [#unConstrData","(case fields [1002 (\\ w (case [2000 [#equalsData (case [#unConstrData"),("poster] #chooseList)))","poster]] #chooseList))])"),("(case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] fields)","[1003 (case [2000 [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]]] fields)]"))
S["a-c"]=rep(B["c"],*J,("(case fields (\\ w (case [#equalsData [[search","(case fields [1002 (\\ w (case [2000 [#equalsData [[search"),("poster] #chooseList))","poster]] #chooseList))]"),("(case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] tag)","[1003 (case [2000 [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]]] tag)]"))
# planted: the same regions with their contents spoiled, so nothing can be copied from them
def spoil(s): return rep(s,("] range] error unit)]","] poster] unit error)]"),("]] #chooseList))]","]] #headList))]"))
S["a-s-planted"]=spoil(S["a-s"])
# d: what the input test returns, with the step that takes the value out
S["d-s"]=rep(B["s"],("[open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]","[1001 [open (\\ _ #headList) [2000 [search [open (\\ r res [1002 (case [2000 [#equalsData r own]] false (constr 1 res))])] ins]]]]"))
S["d-s-planted"]=rep(S["d-s"],("[1001 [open (\\ _ #headList) ","[1001 [open (\\ _ #tailList) "),("false (constr 1 res)","res (constr 1 r)"))
S["d-c"]=rep(B["c"],("[open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]","[1001 [open (\\ _ #headList) [2000 [search [open (\\ r res [1002 (case [2000 [#equalsData r own]] false (constr 1 res))])] ins]]]]"))
# b: the binders that take the waiting arguments, in the award and the refund, with what is passed
for k,r in (("s","fields"),("c","tag")):
    q="[2000 (case [#equalsData "; tail=" (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] "+r+"))]]])"
    S["b-"+k]=rep(B[k],("(case [(case [#unMapData (case g [search [#equalsData poster]])] (\\ _ (case","[1001 (case [(case [2000 [#unMapData (case g [search [#equalsData poster]])]] (\\ _ [2000 (case"),(")) range] error unit)","])) range] error unit)]"),
        ("(\\ w (case [#equalsData","[1002 (\\ w (case [2000 [#equalsData"),("poster] #chooseList))","poster]] #chooseList))]"),("(\\ _ [open [open [open (\\ s _ _ _"+tail,"[1003 (\\ _ [2000 [open [open [open (\\ s _ _ _"+tail[:-1]+"])]"))
if __name__=="__main__":
    for k,s in S.items():
        try: t=uplc.parse(s)
        except Exception as e: print(k,"does not parse",repr(e)[:200]); continue
        (H/f"{k}.src").write_text(s); (H/f"{k}.tok").write_text(" ".join(tok.tok(t))+"\n"); print(k,"ok")
