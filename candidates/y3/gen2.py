"""Folds put into the 11,153 baseline. Writes t*.src beside this file."""
import re; from pathlib import Path
H=Path(__file__).resolve().parent; B=re.sub(r"\s+"," ",(H.parent/"y0/base-11153.src").read_text()).strip()
SE="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
SIG="[search [#equalsData poster]]"
P="[#constrData kt [#mkCons w [#mkCons VAL [#unListData (data 82d87980d87a80)]]]]"
VAL="[open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
P=P.replace("VAL",VAL); PAY=f"[search [#equalsData {P}] "
for x in (SE,SIG,VAL,PAY): assert B.count(x)==1,x
def mk(n,*subs):
    s=B
    for a,b in subs: assert s.count(a)==1,(n,a); s=s.replace(a,b)
    (H/f"{n}.src").write_text(s+"\n")
FAIL="(\\ x error)"
def loop(b): return f"(\\ k raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t {b})]))"
STR=loop(f"[k h (case t [s s] {FAIL})]"); LAZ=loop("[k h (~ (case t [s s]))]")
# t1: tests unchanged, strict rest
mk("t1",(SE,loop(f"[(\\ r (case [k h] r #headList)) (case t [s s] {FAIL})]")))
# t2 strict, t3 lazy: the step sees head and rest, so the lock's fold hands back the output itself: no `false`, no `constr 1`
for n,F,r in (("t2",STR,"rest"),("t3",LAZ,"!rest")):
    v=f"[open (\\ _ #headList) [search [open (\\ r res rest (case [#equalsData r own] {r} [#headList res]))] ins]]"
    has=f"(\\ x [search (\\ h rest (case [#equalsData x h] {r} #headList))])"
    s=B.replace(VAL,v); s=s.replace(SIG,"[has poster]").replace("[search [#equalsData [#constrData","[has [#constrData")
    s=s.replace("] outs","] outs").replace(SE,F+" has "+has)
    # `[search [eq P] outs]` was two applications, now `[has P outs]`
    s=s.replace("(data 82d87980d87a80)]]]]] (case txr","(data 82d87980d87a80)]]]] (case txr")
    (H/f"{n}.src").write_text(s+"\n")
# t4: the search returns the element (hit = h), 3 bits less in the helper; `second` twice opens the lock
s=B.replace(VAL,"[second [second [search (\\ i [#equalsData own [first i]]) ins]]]").replace(SE,SE.replace("#headList","h")+" second [open (\\ _ #headList)]")
a="(case g [search [#equalsData poster]])"; assert s.count(a)==1
s=s.replace("(case [#unMapData "+a+"] (\\ _ rest ","(case g (\\ sg gr [(\\ _ (case [#unMapData [#headList gr]] (\\ _ rest ")
s=s.replace("(\\ kt [search","(\\ kt _ [first [first [first [search",1).replace("(case txr (\\ _ #headList))]))]","(case txr (\\ _ #headList))]]]]))]",1)
s=s.replace("error unit)))","error unit)))) [search [#equalsData poster] sg]]))",1)
(H/"t4.src").write_text(s+"\n")
