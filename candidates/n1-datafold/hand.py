"""Hand variants derived from the record / exact form by text replacement; writes *.src and prints lab price."""
import sys
from pathlib import Path
D=Path(__file__).resolve().parent; R=D.parents[1]; sys.path[:0]=[str(R/"lab"),str(D)]
import uplc,cost,gen
rec=(R/"candidates/gigsy-217.src").read_text(); ex=(R/"candidates/r2-ledger/exact-red.src").read_text()
def sub(s,*ps):
    for a,b in ps:
        assert a in s,a; s=s.replace(a,b)
    return s
V={}
GEN=lambda **k: gen.build({**dict(ex=0,ri="f1h",ro="v",acc="plain",lov=0,hl=0),**k})
LEAF=lambda s:sub(s,(r"(\ s y ![#chooseData y ~[s s [f0 y]] ~y ~y ~y ~y])",r"(\ s y (! [#chooseData y (~ [s s [f0 y]]) (~ y) (~ y) (~ y) (~ y)]))"))
gen_leaf=[(f"leaf-{a}{b}",LEAF(GEN(acc="leaf",lov=1,ri=a,ro=b)[1])) for a in("f1h","h") for b in("v","h")]
V.update(gen_leaf)
# counter descent: D n x goes n steps down the leftmost branch
CNT=r"(\ n x [(\ s [s s n x]) (\ s n y (case n y [s s [#subtractInteger n 1] [f0 y]]))])"
g=GEN(acc="fff",lov=1)[1]
V["counter"]=sub(g.replace("[t range]","[d 3 range]"),(r"t (\ x [f0 [f0 [f0 x]]])","d "+CNT),("[f0 [f0 [f1 h]]]","[d 2 [f1 h]]"),("[f0 [f0 z]]","[d 2 z]"))
# the searched-for value is given one level up: find opens it, v = purpose / redeemer / datum
V["uniform-v"]=sub(rec,("[#equalsData [k h] v]","[#equalsData [k h] [f0 v]]"),("[find f0 [f0 purpose] false]","[find f0 purpose false]"),
  (r"(case fields [find (\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))] purpose)",r"(case fields (\ _ [find (\ o (case [funded [ada [#unValueData [f1 o]]]] red [f0 o])) red]) range)"),
  ("[f0 [f0 (case (case tag","[f0 [f0 [f0 (case (case tag"),("range))]]","range))]]]"),(r"(case signers [find (\ x x) [f0 datum] true])",r"[f0 (case signers [find (\ x x) datum true])]"))
# one generator for both accessors
V["pick"]=sub(rec,(r"f0 (\ x (case [#unConstrData x] (\ _ #headList))) f1 (\ x [#headList (case [#unConstrData x] (\ _ #tailList))])",
  r"p (\ g x (case [#unConstrData x] (\ _ g))) f0 [p #headList] f1 (\ x [#headList [p #tailList x]])"))
# one "must differ" test for both places
V["neq"]=sub(rec,("find (\\ k","neq (\\ a b (case [#equalsData [f0 [f0 a]] b] unit)) find (\\ k"),("(case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)","(case c (case [neq [f1 h] [f0 [f0 z]]] z) z)"),
  ("(case [#equalsData\n     [f0 [f0 (case (case tag","[neq (case (case tag"),("purpose))]]","purpose))"),("true])] unit)","true])]"))
# exact: a script winner has no field left after dropList tag, so it is compared as `red`
V["exact-drop"]=sub(rec,("] datum [f0 o]","] red [f0 o]"),("[f0 [f0 (case (case tag","(case (case [#unConstrData [f0 (case (case tag"),("purpose))]]",r"purpose))]] #dropList) (\ h _ h) red)"))
import itertools
base=ex.replace("#constrData zero","#constrData tag").replace("(\\ zero ins","(\\ _ ins")
V["exact-tag"]=base
V["exact-lov"]=GEN(ex=1,lov=1)[1]
V["exact-drop-lov"]=sub(V["exact-drop"],("ada [#lookupCoin $ $]",r"ada (\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"),("[ada [#unValueData [f1 o]]]","[ada o]"),("[ada [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]","[ada (case ins [find f0 [f0 purpose] false])]"))
for n,s in V.items():
    (D/(n+".src")).write_text(s.strip()+"\n")
    try: r=cost.score(uplc.parse(s)); print(n,r["award"],r["bits"],round(r["steps"]))
    except Exception as e: print(n,type(e).__name__,e)
