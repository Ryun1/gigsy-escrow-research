"""the unified navigators: b-branch, c-cell, d-exists, e-spine"""
from mk import *
o={}
# B: the search is itself a list branch, so it can go straight into `case` or `open`
SB="(\\ test [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) (\\ z z)))])"
PAY="[#equalsData [#constrData tag [#mkCons w [#mkCons [#headList money] [#unListData (data 82d87980d87a80)]]]]]"
TEST="[open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _ (case [#unMapData rd] (\\ _ PAY)))])))]"
o["b-branch"]=prog(F+[("search",SB)],
  sigs="(case g (\\ sg (case [#unListData sg] [search [#equalsData poster]])))",
  pay=f"(case [#unListData (case txr (\\ _ #headList))] [search {PAY}])",
  ins=f"(case [#unListData ins] [search {TEST}])")
# C: a record is a list whose first cell is its tag; one step serves both
STEP="(\\ f k h t (case [f h] (case t k) (\\ z z)))"
o["c-cell"]=prog([("step",STEP),("open","(\\ k x (case [#unConstrData x] [step (\\ _ false) k]))"),("first",FIRST),
  ("search","(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t [step test [s s] h t])]))")])
# E: go down the left spine until the tag is 1 (a finite bound); no `first`
SPINE="[(\\ p [p p]) (\\ s x (case [#unConstrData x] (\\ t fs (case fs (\\ h _ (case t [s s h] h))))))]"
o["e-spine"]=prog(D+[("search",SEARCH)],key="(case [#unConstrData %s] (\\ kt (case kt #headList)))"%INL,
  ref=f"(case [#lessThanEqualsInteger [#unIData [{SPINE} range]] [#unIData [#headList dl]]] tag)")
# D: one function only. G u k x: some cell (h, t) of the list u x has k h t true; else fail. Opening is a hit at the first cell
G="(\\ u k x (case [u x] [(\\ p [p p]) (\\ s h t (case [k h t] (case t [s s]) true))]))"
FI="(\\ x (case [#unConstrData x] (\\ _ fs fs)))"
o["d-exists"]=f"""[(\\ G [(\\ O (\\ ctx (case
 [O (\\ tx cr [O (\\ ins txr (case cr (\\ red more (case more [O' (\\ own opt (case opt [O' (\\ dat _ [O (\\ poster dl
  (case [#dropList 6 txr] (\\ range g (case g (\\ sg g2 (case [G #unListData (\\ h _ [#equalsData h poster]) sg] error
   (case g2 (\\ rd _ (case [#unConstrData red] (\\ tag fields (case fields
     (\\ w more2 (case more2 error (case [#unMapData rd] (\\ _ others (case others error
       (case [O (\\ cred _ (case [#unConstrData cred] (\\ kt fs (case kt (case [#equalsData [#headList fs] poster] true))))) w] error
       [G #unListData (\\ i _ [O (\\ r res (case [#equalsData r own] false (case res [O' (\\ _ money
          [G #unListData (\\ h _ [#equalsData h [#constrData tag [#mkCons w [#mkCons [#headList money] [#unListData (data 82d87980d87a80)]]]]]) (case txr (\\ _ #headList))])]))) i]) ins]))))))
     (case [#lessThanEqualsInteger [#unIData [O (\\ a _ a) range]] [#unIData [#headList dl]]] (case tag error true)))))))))))) dat])]))])))) tx]) ctx]
 error unit))) [G {FI}]]) {G}]"""
import re
# O' K used as a list branch: \\x _. O K x
def fix(s):
    while "[O' " in s:
        i=s.index("[O' "); d=0
        for j in range(i,len(s)):
            d+=s[j]in"[("; d-=s[j]in"])"
            if d==0: break
        s=s[:i]+"(\\ x_ _ [O "+s[i+4:j]+" x_])"+s[j+1:]
    return s
d=fix(o["d-exists"])
# the bound: three openings, compared in the innermost
d=d.replace("(case [#lessThanEqualsInteger [#unIData [O (\\ a _ a) range]] [#unIData [#headList dl]]] (case tag error true))",
 "[O (\\ lb _ [O (\\ ex _ [O (\\ st _ (case [#lessThanEqualsInteger [#unIData st] [#unIData [#headList dl]]] (case tag error true))) ex]) lb]) range]")
o["d-exists"]=d+"\n"
if __name__=="__main__":
    for k,v in o.items(): open(k+".src","w").write(v)
