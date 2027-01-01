"""gen.py: one or more programs for each class the synth search leaves out. Base layouts: fA (context opened twice), fD (named), wD/wA (a hit hands back #headList)."""
from pathlib import Path
G="(\\ p [#unConstrData (case p (\\ _ #headList))])"
CP="[#unConstrData c]"
def dat(rp,g="g"): return f"[{g} (case [{g} {rp}] (\\ _ {g}))]"
A_TX,A_RP=f"[g {CP}]",f"(case {CP} (\\ _ #tailList))"
START="[#unIData (case [g [g [#unConstrData range]]] (\\ _ #headList))]"
def L(tx,op="[#unIData [#headList d]]",st=START): return f"[#unListData (case (case {tx} (\\ _ [#dropList 7])) (\\ range (case [#lessThanInteger {st} {op}] #headList)))]"
def loop(l,hit="unit"): return f"[(\\ s [(case {l} s) s]) (\\ x r s (case [#equalsData x owner] [(case r s) s] {hit}))]"
def named(b): return f"(case (case {CP} #dropList) (\\ tx rp {b}))"
def top(b,g=G): return f"(\\ c [(\\ g {b}) {g}])"
fA=top(f"(case (case {dat(A_RP)} #dropList) (\\ owner d {loop(L(A_TX))}))")
fD=top(named(f"(case (case {dat('rp')} #dropList) (\\ owner d {loop(L('[#unConstrData tx]'))}))"))
O={}
# 1 the loop carries the owner from round to round; it's closed, so the datum's fields go straight into it
def w(tx,search,more="more"): return f"(case (case {tx} (\\ _ [#dropList 7])) (\\ range more (case [#lessThanInteger {START} [#unIData {search}]] unit)))"
carry="(case (case {D} #dropList) (case [#unListData [#headList more]] [(\\ s [s s]) (\\ s x r o (case [#equalsData x o] [(case r [s s]) o] #headList))]))"
O["carry-A"]=top(w(A_TX,carry.replace("{D}",dat(A_RP))))
O["carry-D"]=top(named(w("[#unConstrData tx]",carry.replace("{D}",dat("rp")))))
# 2 one shared [s s]: start and miss are the same function n
def knot(l,hit="(\\ _ _ unit)"): return f"[(\\ n [n {l} (\\ x (case [#equalsData x owner] n {hit}))]) (\\ r s [(case r s) s])]"
O["knot-A"]=top(f"(case (case {dat(A_RP)} #dropList) (\\ owner d {knot(L(A_TX))}))")
O["knot-D"]=top(named(f"(case (case {dat('rp')} #dropList) (\\ owner d {knot(L('[#unConstrData tx]'))}))"))
# 3 the builtin #headList named once
for n,b in (("A",fA),("D",fD)): O["head-"+n]="[(\\ h "+b.replace("#headList","h")+") #headList]"
# 4 helpers that call each other: e picks, g opens what e picks
E="(\\ p (case p (\\ _ #headList)))"
def two(b): return f"(\\ c [(\\ e [(\\ g {b.replace(START,'[#unIData [e [g [g [#unConstrData range]]]]]')}) (\\ p [#unConstrData [e p]])]) {E}])"
O["mutual-A"]=two(f"(case (case {dat(A_RP)} #dropList) (\\ owner d {loop(L(A_TX))}))")
# 5 a helper with a builtin as parameter: m u p = u (pick p); g = m #unConstrData
def par(b): return f"(\\ c [(\\ m [(\\ g {b.replace(START,'[m #unIData [g [g [#unConstrData range]]]]')}) [m #unConstrData]]) (\\ u p [u (case p (\\ _ #headList))])])"
O["param-A"]=par(f"(case (case {dat(A_RP)} #dropList) (\\ owner d {loop(L(A_TX))}))")
# 6 number as parameter: field n of a record
N="(\\ n x [#headList (case [#unConstrData x] (\\ _ [#dropList n]))])"
O["number"]=f"(\\ c [(\\ f [(\\ d [(\\ tx (case [#lessThanInteger [#unIData [f 0 [f 0 [f 0 [f 7 tx]]]]] [#unIData [f 1 d]]] [(\\ s [(case [#unListData [f 8 tx]] s) s]) (\\ x r s (case [#equalsData x [f 0 d]] [(case r s) s] unit))])) [f 0 c]]) [f 0 [f 1 [f 2 c]]]]) {N}])"
# 7 the waiting rest goes to an opener: q k p opens p's second element or first field and gives the pair to k
Q="(\\ k p [k [#unConstrData (case p (\\ _ #headList))]])"
S7=f"[q [q (\\ k (case [#lessThanInteger [#unIData (case k (\\ _ #headList))] [#unIData [#headList d]]] #headList))] [#unConstrData range]]"
def opener(tx,K): return f"(\\ c [(\\ q (case (case {CP} #dropList) (\\ tx [q (\\ i (case i (\\ _ [q [q (\\ e (case (case e #dropList) (\\ owner d {K})))]])))]))) {Q}])"
O["rest-to-opener"]=opener("",loop(f"[#unListData (case (case [#unConstrData tx] (\\ _ [#dropList 7])) (\\ range {S7}))]"))
# 8 a reader (first of the list, as a number) that takes both waiting lists
T="(\\ l [#unIData [#headList l]])"
def rd(rp,tx,wrap): return f"(\\ c [(\\ g [(\\ t {wrap(f'(case (case {tx} (\\ _ [#dropList 7])) (\\ range more (case [#lessThanInteger (case [g [g [#unConstrData range]]] (\\ _ t)) (case (case {dat(rp)} #dropList) (\\ owner {loop('[#unListData [#headList more]]','t')}))] unit)))')}) {T}]) {G}])"
O["reader-A"]=rd(A_RP,A_TX,lambda b:b); O["reader-D"]=rd("rp","[#unConstrData tx]",named)
# 9 three things bound at once by a constr
O["constr-D"]="(\\ c (case (constr 0 "+G+" "+CP+" #headList) (\\ g q h "+f"(case (case {dat('(case q (\\ _ #tailList))')} #dropList) (\\ owner d {loop(L('[g q]'))}))".replace("#headList","h")+")))"
# 10 pick by the time test in place of a refusal: signers if it's time, else the range, which unListData refuses
def pick(tx,rp,wrap): return top(wrap(f"(case (case {dat(rp)} #dropList) (\\ owner d {loop(f'[#unListData (case (case {tx} (\\ _ [#dropList 7])) (\\ range more [#ifThenElse [#lessThanInteger {START} [#unIData [#headList d]]] range [#headList more]]))]')}))"))
O["pick-A"]=pick(A_TX,A_RP,lambda b:b)
# 11 difference of the times as the number to drop
O["minus-A"]=top(f"(case (case {dat(A_RP)} #dropList) (\\ owner d {loop(f'[#unListData (case (case {A_TX} (\\ _ [#dropList 7])) (\\ range more [#headList [#dropList [#subtractInteger [#unIData [#headList d]] {START}] more]]))]')}))")
O["fA"]=fA; O["fD"]=fD
for n,s in O.items(): Path(__file__).with_name(n+".src").write_text(s+"\n")
