"""gen.py: writes the table-driven escrows of this folder (each one a whole program built from shared text)."""
W="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
O="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
SND="(\\ _ #headList)"
TIN="[O (\\ r res (case [#equalsData r own] false (constr 1 res)))]"
C="[#unListData (data 82d87980d87a80)]"
def V(x): return f"[O {SND} {x}]"
def P(w,val,con="kt",c=C): return f"[#constrData {con} [#mkCons {w} [#mkCons {val} {c}]]]"
OUTS=f"(case tx {SND})"
CRED=lambda w:f"[#unConstrData (case [#unConstrData {w}] {SND})]"
LT=lambda v:f"[#lessThanEqualsInteger [#unIData {v}] [#unIData [#headList dl]]]"
def prog(core,defs):
    d=" ".join(f"{n} {e}" for n,e in defs)
    return f"(let ({d}) [O [O (\\ ins tx cr (case cr (\\ red more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl nil _ (case [#dropList 6 tx] (\\ rg u {core})))]]))]))))]])\n"
WO=[("W",W),("O",O)]
VAL=V(f"[W {TIN} ins]")
out={}
SIG="[#unMapData (case u [W [#equalsData cre]])]"
def end(x): return f"(case {x} error unit)"
START="(case tag red rg)"
# 0 control: s8h rebuilt
s8=f"(\\ kt cs (case tag [#equalsData cre [[W [#equalsData {P('w',VAL)}] {OUTS}] cs]] {LT('[#headList cs]')}))"
out["ctl-s8h"]=prog(end(f"(case [#unConstrData red] (\\ tag (case {SIG} (\\ _ [O (\\ w (case (case {CRED('w')} {s8}) #chooseList)) {START}]))))"),WO)
# 1 rows: one choice by tag hands over a row (start, test, pick), kept in a constr
row="(case (case tag (constr 0 red [#equalsData cre] (\\ w kt [W [#equalsData %s] %s])) (constr 0 rg (\\ v %s) (\\ _ _ #headList))) (\\ start check pick %s))"
shared=f"(case {SIG} (\\ _ [O (\\ w (case [check (case {CRED('w')} [pick w])] #chooseList)) start]))"
out["rows-constr"]=prog(end(f"(case [#unConstrData red] (\\ tag {row%(P('w',VAL),OUTS,LT('v'),shared)}))"),WO)
# 2 rows as arguments of the shared walk
sh=f"(\\ start check pick {shared})"
out["rows-call"]=prog(end(f"[(\\ go (case [#unConstrData red] (\\ tag (case tag [go red [#equalsData cre] (\\ w kt [W [#equalsData {P('w',VAL)}] {OUTS}])] [go rg (\\ v {LT('v')}) (\\ _ _ #headList)])))) {sh}]"),WO)
# 3 demands as one Data list [key, where, key, where ..], discharged by one loop; the refund's list is the award's tail
B="(\\ d [(\\ s [s s d]) (\\ s d (case d (\\ key r (case r (\\ raw r [(\\ _ [s s r]) [W [#equalsData key] raw]]))) unit))])"
DR="[#mkCons cre [#mkCons sigs nil]]"
dem=f"[(case tag (\\ d [#mkCons {P('w',VAL)} [#mkCons {OUTS} d]]) (\\ d d)) {DR}]"
chk=f"(case tag [#equalsData cre [#headList cs]] {LT('[#headList cs]')})"
D3=lambda run: end(f"(case u (\\ sigs reds (case [#unConstrData red] (\\ tag (case [#unMapData [#headList reds]] (\\ _ [O (\\ w (case {CRED('w')} (\\ kt cs (case {run} (case {chk} #chooseList))))) {START}]))))))")
out["demands-list"]=prog(D3(f"[B {dem}]"),WO+[("B",B)])
# 3b the loop used once, so not named
B1="[(\\ s [s s %s]) (\\ s d (case d (\\ key r (case r (\\ raw r [(\\ _ [s s r]) [W [#equalsData key] raw]]))) unit))]"
out["demands-once"]=prog(D3(B1%dem),WO)
# 3c one loop only for keys and demands, inputs by the same loop's body through a projection is a second loop
G="(\\ s key d l (case l (\\ h t (case [#equalsData key h] [s s key d t] (case d (\\ k r (case r (\\ raw r [s s k r [#unListData raw]]))) unit)))))"
dem2=f"[(case tag (\\ d [#mkCons {P('w',VAL)} [#mkCons {OUTS} d]]) (\\ d d)) nil]"
out["demands-fused"]=prog(D3(f"[(\\ g [g g cre {dem2} [#unListData sigs]]) {G}]"),WO)
# 4 any of any: the search answers a bool, the payment is looked for in every list the transaction has left
A="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s] false) true))] false))"
def anyp(where): 
    pay=P('w',"[O "+SND+" [#headList res]]")
    f=f"[A [A [#equalsData {pay}]] [#listData tx]]" if where else f"[A [#equalsData {pay}] {OUTS}]"
    T=f"[O (\\ r res (case [#equalsData r own] false {f}))]"
    aw=f"(case [A {T} ins] false [#equalsData cre [#headList cs]])"
    aw=f"(case [A {T} ins] error [#equalsData cre [#headList cs]])"
    c=f"(case tag {aw} {LT('[#headList cs]')})"
    return prog(end(f"(case u (\\ sigs reds (case [A [#equalsData cre] sigs] error (case [#unConstrData red] (\\ tag (case [#unMapData [#headList reds]] (\\ _ [O (\\ w (case (case {CRED('w')} (\\ kt cs {c})) #chooseList)) {START}])))))))"),[("A",A),("O",O)])
out["any-any"]=anyp(True); out["any-plain"]=anyp(False)
# 5 a finder that hands itself back, demands waiting on the stack: signers, then inputs, the payment inside the input's test
Z="[(\\ w [w w]) (\\ w test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) [w w]))]))]"
pay=P('w',"[O "+SND+" [#headList res]]")
Tz=f"[O (\\ r res (case [#equalsData r own] false (constr 1 [z [#equalsData {pay}] {OUTS}])))]"
c=f"(case tag (case (constr 0 [z {Tz} ins]) (\\ _ [#equalsData cre [#headList cs]])) {LT('[#headList cs]')})"
out["self-back"]=prog(end(f"(case u (\\ sigs reds [(\\ z (case [#unConstrData red] (\\ tag (case [#unMapData [#headList reds]] (\\ _ [O (\\ w (case (case {CRED('w')} (\\ kt cs {c})) #chooseList)) {START}]))))) [{Z} [#equalsData cre] sigs]]))"),[("O",O)])
for n,s in out.items(): open(n+".src","w").write(s)
# 6 rows of two: where to start and what to do with the third record
act_a=f"(\\ w kt cs [#equalsData cre [[W [#equalsData {P('w',VAL)}] {OUTS}] cs]])"
act_r=f"(\\ _ _ cs {LT('[#headList cs]')})"
shared2=f"(case {SIG} (\\ _ [O (\\ w (case (case {CRED('w')} [act w]) #chooseList)) start]))"
out2={}
out2["rows2-constr"]=prog(end(f"(case [#unConstrData red] (\\ tag (case (case tag (constr 0 red {act_a}) (constr 0 rg {act_r})) (\\ start act {shared2}))))"),WO)
out2["rows2-call"]=prog(end(f"[(\\ go (case [#unConstrData red] (\\ tag (case tag [go red {act_a}] [go rg {act_r}])))) (\\ start act {shared2})]"),WO)
# rows2 on the stack: the choice hands start to the opener, act waits beneath
out2["rows2-stack"]=prog(end(f"(case [#unConstrData red] (\\ tag (case {SIG} (\\ _ [(case tag (\\ k [k red {act_a}]) (\\ k [k rg {act_r}])) [O (\\ w r act (case (case {CRED('w')} [act w]) [#chooseList r]))]]))))"),WO)
# 7 a second dispatch on the credential's tag (safe here: the payment is still chosen by the redeemer's tag)
F=f"(case tag [W [#equalsData {P('w',VAL,'tag')}] {OUTS}] #headList)"
out2["kt-test"]=prog(end(f"(case [#unConstrData red] (\\ tag (case {SIG} (\\ _ [O (\\ w (case (case {CRED('w')} (\\ kt cs [(case kt [#equalsData cre] (\\ v {LT('v')})) [{F} cs]])) #chooseList)) {START}]))))"),WO)
# 8 the payment's search is the whole of the input's test, ends fail by themselves
Wu=W.replace("#headList))]","unit))]")
pay=P('w',"[O "+SND+" [#headList res]]")
T8=f"[O (\\ r res (case [#equalsData r own] false (case [A [#equalsData {pay}] {OUTS}] true)))]"
c8=f"(case tag (case [A {T8} ins] [#equalsData cre [#headList cs]]) {LT('[#headList cs]')})"
out2["any-fail"]=prog(end(f"(case u (\\ sigs reds (case [A [#equalsData cre] sigs] (case [#unConstrData red] (\\ tag (case [#unMapData [#headList reds]] (\\ _ [O (\\ w (case (case {CRED('w')} (\\ kt cs {c8})) #chooseList)) {START}])))))))"),[("A",Wu),("O",O)])
for n,s in out2.items(): open(n+".src","w").write(s)
