"""Every combination of loop, order of the tests, place of the one-redeemer pick and place of the datum, for shop, swap and time-lock.
Bits are exact (lab/uplc.py, padding of the empty strings included). Writes the smallest of each to out/, for chk.sh to price."""
import sys, itertools, pathlib
R="/Users/xxxx/auto-research/gigsy-escrow-research"; sys.path.insert(0,R+"/lab"); import uplc
O="(\\ k x (case (case [#unConstrData x] #dropList) k))"
MAP="[#unMapData [#headList [#dropList 8 t]]]"; G=f"(case {MAP} (\\ _ #chooseList))"
def H(l,g): return f"(case {l} {G})" if g else f"[#headList {l}]"
def H2(l): return f"(case {l} (\\ _ #headList))"
LOOPS={  # test T (true is a hit), outputs L -> loop
 "s-last": lambda T,L: f"[(\\ s [(case {L} s) s]) [o (\\ a v r s (case {T} [(case r s) s] unit))]]",
 "s-first":lambda T,L: f"[(\\ s (case {L} [s s])) (\\ s [o (\\ a v r (case {T} (case r [s s]) unit))])]",
 "s-inner":lambda T,L: f"(case {L} [(\\ s [s s]) (\\ s [o (\\ a v r (case {T} (case r [s s]) unit))])])",
 "stack":  lambda T,L: f"[(\\ z [z z {L}]) (\\ z l (case l [o (\\ a v (case {T} [z z] (\\ _ unit)))]))]",
 "miss":   lambda T,L: f"[(\\ n [n {L} [o (\\ a v (case {T} n (\\ _ _ unit)))]]) (\\ r s [(case r s) s])]",
}
def tests(E,A,P):  # equality, amount paid, price: all ways to join them
    le=f"[#lessThanEqualsInteger {P} {A}]"; lt=f"[#lessThanInteger {A} {P}]"
    yield "eq,le",f"(case {E} false {le})"; yield "le,eq",f"(case {le} false {E})"; yield "lt,eq",f"(case {lt} {E} false)"
def outer(where,body,m,rest):
    ig="_ _ _"
    if where=="tx first": return f"[(\\ o [o [o (\\ _ t i (case [#tailList i] [o [o [o (\\ {m} {rest} {ig} {body})]]]))]]) {O}]"
    if where=="datum first": return f"[(\\ o [o (\\ x i (case [#tailList i] [o [o [o (\\ {m} {rest} {ig} [o (\\ _ t {body}) x])]]]))]) {O}]"
    if where=="tx inside": return f"[(\\ o [o [o (\\ _ t i (case (case i (\\ _ r r)) [o [o [o (\\ {m} {rest} {ig} {body})]]]))]]) {O}]"
def shop():
    for (lo,L),g,E,w in itertools.product(LOOPS.items(),("value","price","outs"),("[#equalsData a m]","[#equalsData m a]"),("tx first","datum first","tx inside")):
        outs="[#unListData "+(f"(case [#tailList t] {G})" if g=="outs" else H2("t"))+"]"
        A=f"[#lookupCoin $ $ [#unValueData {H('v',g=='value')}]]"; P=f"[#unIData {H('f',g=='price')}]"
        for tn,T in tests(E,A,P): yield (lo,g,tn,w,E[13:]),outer(w,L(T,outs),"m","f")
def swap():
    for (lo,L),g,E,w,op in itertools.product(LOOPS.items(),("value","name"),("[#equalsData a m]",),("tx first","datum first"),("in loop","outside","args")):
        A=f"[#lookupCoin [#unBData p] [#unBData {H('g',g=='name')}] [#unValueData {H('v',g=='value')}]]"; P=f"[#unIData {H2('g')}]"; outs=f"[#unListData {H2('t')}]"
        for tn,T in tests(E,A,P):
            if op=="in loop": T=T.replace(f"[#lessThanEqualsInteger {P} {A}]",f"(case f (\\ p g [#lessThanEqualsInteger {P} {A}]))").replace(f"[#lessThanInteger {A} {P}]",f"(case f (\\ p g [#lessThanInteger {A} {P}]))"); b=L(T,outs)
            elif op=="outside": b=f"(case f (\\ p g {L(T,outs)}))"
            else:   # the policy opened by case as the datum's rest arrives: the branch is the loop
                b=f"[(\\ q (case f (\\ p g {L(T.replace('[#unBData p]','q') if 0 else T,outs)}))) unit]"
            yield (lo,g,tn,w,op),outer(w,b,"m","f")
def timelock():
    g="(\\ p [#unConstrData (case p (\\ _ #headList))])"
    ctx={"named":("[#unConstrData x]","[g i]",lambda b:f"(case (case [#unConstrData c] #dropList) (\\ x i {b}))"),
         "named2":("[#unConstrData x]","[g i]",lambda b:f"(case [#unConstrData c] (\\ _ f (case f (\\ x i {b}))))"),
         "twice":("[g [#unConstrData c]]","[g (case [#unConstrData c] (\\ _ #tailList))]",lambda b:b),
         "twice2":("[g [#unConstrData c]]","(case (case [#unConstrData c] #dropList) (\\ _ g))",lambda b:b),
         "fields":("[#unConstrData [#headList f]]","(case f (\\ _ g))",lambda b:f"(case [#unConstrData c] (\\ _ f {b}))"),
         "pair":("[g q]","[g (case q (\\ _ #tailList))]",lambda b:f"[(\\ q {b}) [#unConstrData c]]")}
    lp={"s-last":lambda L,h:f"[(\\ s [(case {L} s) s]) (\\ a r s (case [#equalsData a m] [(case r s) s] {h}))]",
        "s-first":lambda L,h:f"[(\\ s (case {L} [s s])) (\\ s a r (case [#equalsData a m] (case r [s s]) {h}))]",
        "stack":lambda L,h:f"[(\\ z [z z {L}]) (\\ z l (case l (\\ a (case [#equalsData a m] [z z] (\\ _ {h})))))]",
        "ends in s":lambda L,h:f"[(\\ s (case {L} [s s])) (\\ s a (case [#equalsData a m] (\\ r (case r [s s])) (\\ _ {h})))]"}
    dt={"drop":(lambda D,b:f"(case (case {D} #dropList) (\\ m d {b}))","m","[#unIData [#headList d]]"),
        "case":(lambda D,b:f"(case {D} (\\ _ e (case e (\\ m d {b}))))","m","[#unIData [#headList d]]"),
        "fields":(lambda D,b:f"(case {D} (\\ _ e {b}))","[#headList e]","[#unIData (case e (\\ _ #headList))]")}
    st="[#unIData (case [g [g [#unConstrData n]]] (\\ _ #headList))]"
    for (cn,(TX,PU,wr)),(ln,lo),(dn,(dw,m,P)) in itertools.product(ctx.items(),lp.items(),dt.items()):
        D=f"[g (case {PU} (\\ _ g))]"; TF=f"(case {TX} (\\ _ [#dropList 7]))"
        b=dw(D,lo(f"[#unListData (case {TF} (\\ n (case [#lessThanInteger {st} {P}] #headList)))]","unit").replace("[#equalsData a m]",f"[#equalsData a {m}]"))
        yield (cn,ln,dn,"range picks the signers"),f"(\\ c [(\\ g {wr(b)}) {g}])"
        if dn!="fields":
            hit="#headList"; w=dw(D,lo("[#unListData [#headList j]]",hit)).replace("(\\ m d ","(\\ m ")
            yield (cn,ln,dn,"hit picks the deadline"),"(\\ c [(\\ g "+wr(f"(case {TF} (\\ n j (case [#lessThanInteger {st} [#unIData {w}]] unit)))")+f") {g}])"
out=pathlib.Path("out"); out.mkdir(exist_ok=True)
for n,f in (("shop",shop),("swap",swap),("time-lock",timelock)):
    rows=sorted(((uplc.bits(uplc.parse(s)),k,s) for k,s in f()),key=lambda r:r[0])
    print(f"\n{n}: {len(rows)} programs"); 
    for i,(b,k,s) in enumerate(rows[:14]): print(b,k); (out/f"{n}-{i:02}.src").write_text(s+"\n")
