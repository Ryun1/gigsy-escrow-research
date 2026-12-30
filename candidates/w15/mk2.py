D="candidates/w15/"
import sys; sys.path.insert(0,D)
from mk import S,MAP,LEQ,prog,aw,pay
L=open("candidates/r3-orch/UNSAFE-10937-notag.src").read()
HIT="false (constr 1 res25)"; assert L.count(HIT)==1
def w(n,t): open(D+n,"w").write(t)
# question 2: tag tested on the hit / before the comparison
w("h1-hit.src",L.replace(HIT,"false (case fields18 (constr 1 res25))"))
w("h2-hitres.src",L.replace(HIT,"false (constr 1 (case fields18 res25))"))
w("h3-before.src",L.replace("(case [#equalsData own8 r24] "+HIT+")","(case fields18 (case [#equalsData own8 r24] "+HIT+"))"))
# question 2: a front item: search takes its list already spread; the input search starts at w, then the inputs
S2="(let (search (\\ test [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]) open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) "
A=("(\\ w (case [#equalsData (case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt (case [#unListData (case txr (\\ _ #headList))] "
   "[search [#equalsData [#constrData kt [#mkCons w [#mkCons [open (\\ _ #headList) [search [open (\\ r res (case [#equalsData own r] tag (constr 1 res)))] w [#unListData ins]]] [#unListData (data 82d87980d87a80)]]]]]]))) poster] #chooseList))")
R="(\\ _ [open [open [open (\\ s _ _ _ "+LEQ+")]]])"
F=prog("_ _","(\\ range g %s)","(case [(case [#unMapData (case g (\\ sg (case [#unListData sg] [search [#equalsData poster]])))] (\\ _ (case [#unConstrData red] (\\ tag fields (case fields "+A+" "+R+"))))) range] error unit)")
w("h4-front.src",F.replace(S,S2))
# question 1: extra as the fields of NoDatum, tag as both constructors, key by dropList
VAL="[open (\\ _ #headList) [search [open (\\ r res (case [#equalsData own r] false (constr 1 res)))] ins]]"
def p(a,b,c,kt):
    P="[search [#equalsData [#constrData %s [#mkCons w [#mkCons %s [#mkCons [#constrData %s %s] closed]]]]] (case txr (\\ _ #headList))]"%(a,VAL,b,c)
    X="(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] %s)"
    H=X%("(\\ kt "+P+")") if kt else "["+P+" "+X%"#dropList"+"]"
    return prog("_ _","[open [open (\\ bnd closed _ g %s)]]","(case (case "+MAP+" (\\ _ rest (case [#unConstrData red] (\\ tag fields (case fields (\\ w extra (case [#equalsData "+H+" poster] rest)) [open (\\ s _ "+LEQ+") bnd]))))) error unit)")
w("q1-tagtag-drop.src",p("tag","tag","extra",False))
w("UNSAFE-q1-kt-extra.src",p("tag","kt","extra",True))
w("q1-ktkt-casetag.src",p("kt","kt","extra",True).replace("(case fields (\\ w extra","(case tag (case fields (\\ w extra").replace("poster] rest)) [open","poster] rest))) [open").replace(LEQ,LEQ.replace("] tag)","] fields)")))
