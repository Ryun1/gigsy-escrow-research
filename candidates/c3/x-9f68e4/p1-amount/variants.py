ks=("shop","swap")
for k in ks: add(k,"base",std(loop(k,AND(amt(k)))),0,"the best one's layout")
# ---- 2: the amount read another way
hu=lambda x: f"[#headList [#unMapData {x}]]"
P="[#unIData [#headList f]]"
LAM="(\\ _ "
walk=lambda v: f"(case [#headList (case {hu(v)} {LAM}#unMapData))] {LAM}#unIData))"
add("shop","2-walk",std(loop("shop",AND(f"[#lessThanEqualsInteger {P} {walk(G)}]"))),2,"ADA as the first entry of the map, twice")
add("shop","2-walk-op",std(loop("shop",AND(f"[#lessThanEqualsInteger {P} (case [#headList (case [#headList [q {G}]] {LAM}q))] {LAM}#unIData))]")).replace("#unMapData","q"),h=[("q","#unMapData")]),2,"the same, #unMapData named: three uses")
add("shop","2-walk-help",std(loop("shop",AND(f"[#lessThanEqualsInteger {P} [#unIData [w [w {G}]]]]")),h=[("w",f"(\\ x (case {hu('x')} (\\ _ y y)))")]),2,"a helper: what the first entry of a map holds")
for k in ks:
    kv="$ $" if k=="shop" else None
    A="[#unIData [#headList f]]"
    if k=="shop":
        put=lambda e: f"[#insertCoin $ $ {A} {e}]"; wrap=lambda b: b
    else:
        put=lambda e: f"[#insertCoin [#unBData p] [#unBData [#headList g]] [#unIData (case g (\\ _ #headList))] {e}]"; wrap=lambda b: f"(case f (\\ p g {b}))"
    add(k,"UNSAFE-2-contains",std(loop(k,AND(f"[(\\ w {wrap('[#valueContains w '+put('w')+']')}) [#unValueData {G}]]"))),2,"valueContains, the amount written into the value itself")
    add(k,"UNSAFE-2-contains-empty",std(loop(k,AND(wrap(f"[#valueContains [#unValueData {G}] {put('[#unValueData (data a0)]')}]")))),2,"valueContains, against a Value of one entry")
    add(k,"UNSAFE-2-contains-once",std(wrap(f"[(\\ w {loop(k,AND(f'[#valueContains [#unValueData {G}] w]'))}) {put('[#unValueData (data a0)]')}]")),2,"that Value built once, before the loop")
    add(k,"UNSAFE-2-contains-scale",std(loop(k,AND(f"[(\\ w {wrap('[#valueContains w '+put('[#scaleValue 0 w]')+']')}) [#unValueData {G}]]"))),2,"the empty Value as 0 times the output's")
    # a comparison that ends in a fixed Value: put min.. isn't there; insert the amount, compare whole Values as Data (true only for the exact amount)
    add(k,"UNSAFE-2-equal",std(loop(k,AND(f"[(\\ w {wrap('[#equalsData [#valueData w] [#valueData '+put('w')+']]')}) [#unValueData {G}]]"))),2,"hole: refuses who pays more; the cheapest comparison of whole Values")
# ---- 4: a loop on a list chosen by the test
A=amt
for k in ks:
    go={"shop":lambda y,b: f"[(case {y} s {b}) s]" , "swap":lambda y,b: f"(case {y} [s s] {b})"}[k]
    b1={"shop":"error (\\ _ unit)","swap":"error unit"}[k]
    y=f"(case {EQ} r (case {A(k)} r %s))"
    add(k,"4-choose-int",std(loop(k,None,F=go(y%"2",b1))),4,"the test chooses the next list, a hit chooses the number 2: third branch")
    add(k,"4-choose-constr",std(loop(k,None,F=go(y%"(constr 2)",b1))),4,"the same with an empty constr 2")
    add(k,"4-choose-join",std(loop(k,None,F=go(f"(case (case {EQ} false {A(k)}) r (constr 2))",b1))),4,"one bool, then the list or constr 2")
    # nil gives the second branch back: a function, which isn't unit; a hit hands it unit
    if k=="shop": F="[(case "+y%"(constr 1 (\\ _ unit))"+" s (\\ u u)) s]"
    else: F="(case "+y%"(constr 1 unit)"+" [s s] (\\ u u))"
    add(k,"4-choose-id",std(loop(k,None,F=F)),4,"an empty list gives a function, a hit gives it unit")
    # the rest of the search first, as a value
    add(k,"4-fold",std(f"[(\\ s [s s {OUTS}]) (\\ s l (case l [o (\\ a v r [(\\ q (case {EQ} q (case {A(k)} q unit))) [s s r]])] false))]"),4,"the search of the rest is a value, named: a miss gives it back")
    add(k,"4-fold-bool",std(f"[(\\ s [s s {OUTS}]) (\\ s l (case l [o (\\ a v r (case (case {EQ} false {A(k)}) [s s r] unit))] false))]"),4,"control for the fold: the end of the list a value, no name")
# ---- 5: the test as a subtraction
add("shop","UNSAFE-5-drop",std(loop("shop",None,F=f"(case (case {EQ} n [#dropList [#subtractInteger {P} [#lookupCoin $ $ [#unValueData {G}]]] f]) (\\ _ _ unit) [(case r s) s])"),junk="n _ _"),5,"hole: dropList costs by the size of the number, also a negative one: more than 5.1 ADA off, either way, is over the budget")
sl=lambda a,b,B: f"[#sliceByteString [#subtractInteger {a} {b}] 1 {B}]"
add("shop","5-slice",std(loop("shop",None,F=f"(case (case {EQ} false [#equalsByteString (bytes 00) {sl(P,'[#lookupCoin $ $ [#unValueData '+G+']]','(bytes 00)')}]) [(case r s) s] unit)")),5,"sliceByteString for dropList: its cost doesn't grow with the number")
# ---- 6: address and amount in one test
for k in ks:
    inp=lambda s: s.replace("(\\ _ t i","(\\ inp t i",1)
    add(k,"6-pick",inp(std(loop(k,f"[#equalsData a (case {A(k)} inp m)]"))),6,"h15a again: the wrong amount compares with the inputs")
    add(k,"6-rebuild",f"[(\\ o [o [o (\\ _ t i (case [#tailList i] [o [o (\\ d _ _ _ (case (case [#unConstrData d] #dropList) (\\ _ f {loop(k,f'[#equalsData d [#constrData 0 [#mkCons a (case {A(k)} nil f)]]]')})))]]))]]) {O}]",6,"the datum rebuilt from the output's address and compared whole; too little breaks it")
add("shop","UNSAFE-6-key",std(loop("shop",f"[#lessThanEqualsInteger {P} [#lookupCoin (case {EQ} (bytes 00) $) $ [#unValueData {G}]]]")),6,"hole: a price of 0 or less. A wrong address looks up a token nobody has")
add("shop","UNSAFE-6-zero",std(loop("shop",f"[#lessThanEqualsInteger {P} (case {EQ} 0 [#lookupCoin $ $ [#unValueData {G}]])]")),6,"hole: a price of 0 or less")
add("swap","UNSAFE-6-key",std(loop("swap",f"(case f (\\ p g [#lessThanEqualsInteger [#unIData (case g (\\ _ #headList))] [#lookupCoin (case {EQ} $ [#unBData p]) [#unBData [#headList g]] [#unValueData {G}]]]))")),6,"hole: an amount of 0 or less. A wrong address looks among the ADA (whose token name is empty)")
# ---- 3: helpers with a number, helpers that call each other
N="(\\ n l [#headList [#dropList n l]])"; NR="(\\ n x [#headList (case [#unConstrData x] (\\ _ [#dropList n]))])"
OUT1="[#unListData [q 1 t]]"; PK="(case [#unMapData [q 8 t]] (\\ _ #chooseList))"
for k in ks:
    b=std(loop(k,AND(A(k))),h=[("q",N)]); add(k,"3-n-list",b.replace(PICK,PK).replace(OUTS,OUT1),3,"`q n l`, field n of a list: outputs and redeemers")
    add(k,"3-n-list-one",b.replace(PICK,PK),3,"the same for the redeemers only")
    AR=amt(k); F2=lambda n: f"[q {n} d]"
    if k=="shop": AR=AR.replace("[#headList f]",F2(1))
    else: AR=AR.replace("(case f (\\ p g ","",1)[:-2].replace("(case g (\\ _ #headList))",F2(3)).replace("[#headList g]",F2(2)).replace("#unBData p","#unBData "+F2(1))
    t=f"[(\\ q (\\ c (case [#unConstrData [q 0 c]] (\\ _ t [(\\ d {loop(k,'(case [#equalsData a [q 0 d]] false '+AR+')')}) [q 0 [q 1 [q 2 c]]]])))) {NR}]"
    dt=lambda s: s.replace("(case t (\\ _ #headList))","[#headList [#dropList 2 t]]").replace("[#dropList 8 t]","[#dropList 9 t]")
    add(k,"3-n-record",f"[(\\ o {dt(t)}) {O}]",3,"`q n x`, field n of a record, for every field but the output's")
    t2=t.replace("(case v "+PICK+")","[q 1 e]")
    add(k,"3-oo",std(loop(k,AND(A(k)))).replace("[(\\ o [o [o (","[(\\ o [(\\ oo [oo (",1).replace("(case [#tailList i] [o [o [o (\\","(case [#tailList i] [oo [o (\\",1),3,"")
    s=std(loop(k,AND(A(k)))); s=s.replace("[(\\ o [o [o (","[(\\ o [(\\ z [z (",1).replace("(case [#tailList i] [o [o [o (\\","(case [#tailList i] [z [o (\\",1)
    s=s.replace(f"]]))]]) {O}]",f"]))]) (\\ k [o [o k]])]) {O}]"); add(k,"3-oo",s,3,"`z k = o (o k)`: two openings in one name, used twice")

# ---- 5 and 6 in one: slice the seller's bytes away when it's too little, then one comparison of bytes
SL=lambda C,P: f"[#equalsByteString [#serialiseData a] [#sliceByteString [#subtractInteger {P} {C}] 999 [#serialiseData m]]]"
CW=f"[#lookupCoin [#unBData p] [#unBData [#headList g]] [#unValueData {G}]]"; PW="[#unIData (case g (\\ _ #headList))]"; CS=f"[#lookupCoin $ $ [#unValueData {G}]]"
add("shop","UNSAFE-6-slice",std(loop("shop",SL(CS,P))),6,"hole: an address whose bytes are the end of the seller's, if there is one. One comparison for both")
add("swap","UNSAFE-6-slice",std(loop("swap","(case f (\\ p g "+SL(CW,PW)+"))")),6,"the same")
# ---- 7: the counter's shared branch
for k in ks:
    LT=f"[#lessThanInteger {CS} {P}]" if k=="shop" else f"(case f (\\ p g [#lessThanInteger {CW} {PW}]))"
    for n,x in (("leftover","n"),("true","true"),("unit","unit")):
        add(k,"7-join-"+n,std(loop(k,None,F=f"(case (case {EQ} {x} {LT}) unit {MISS[k]})"),junk="n _ _"),7,"address and amount joined by "+{"n":"a leftover empty list: 1 bit more than a constant","true":"`true`, the test turned round (control)","unit":"unit"}[x])
    zf=lambda body,end="": f"[(\\ z [z z {OUTS}]) (\\ z l (case l [o (\\ a v {body})]{end}))]"
    add(k,"7-z-base",std(zf(f"(case (case {EQ} false {amt(k)}) [z z] (\\ _ unit))")),7,"the counter's search with one test (control: stack/z1)")
    add(k,"7-z-shared",std(zf(f"(case (case {EQ} unit (case {amt(k)} unit (constr 0 n))) [z z])"," (\\ _ unit)"),junk="n _ _"),7,"both misses and the hit share [z z]; the hit sends it an empty list, whose end takes the rest and gives unit")
# ---- 8: field9's parts
MAP="[#unMapData [#headList [#dropList 8 t]]]"; NUL=f"(case {MAP} (\\ _ #nullList))"; AFTER="(case [#dropList 8 t] (\\ m2 (case [#unMapData m2] (\\ _ #chooseList))))"
for k in ks:
    V0=lambda s: s.replace(G,"[#headList v]")
    LT=f"[#lessThanInteger {CS} {P}]" if k=="shop" else f"(case f (\\ p g [#lessThanInteger {CW} {PW}]))"
    add(k,"UNSAFE-8-null",std(loop(k,None,F=f"(case (case {EQ} {NUL} {V0(LT)}) unit {MISS[k]})")),8,"hole: opens with two redeemers. #nullList for the `true` of a wrong address")
    add(k,"8-after",std(loop(k,None,F=f"(case (case {EQ} false {V0(A(k))}) {MISS[k]} (case [{AFTER} n] (\\ _ _ unit)))"),junk="n _ _"),8,"the fields after the redeemers, or a leftover [], opened by the hit")
    add(k,"8-after-false",std(loop(k,None,F=f"(case (case {EQ} n {V0(LT)}) (case [{AFTER} n] (\\ _ _ unit)) {MISS[k]})"),junk="n _ _"),8,"the same with the leftover [] as the join")
    add(k,"8-tail-pick",std(loop(k,AND(V0(A(k)))).replace("(case t (\\ _ #headList))",f"(case [#tailList t] {PICK})")),8,"the pick on element 1 of the transaction's rest (the outputs)")
