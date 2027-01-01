"""frames.py   writes the frame designs of agent escrow2 (steps 3 and 4). Every file is for check.sh."""
Wh=lambda hit:"(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) "+hit+"))]))"
W=Wh("#headList"); O="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"; Od="(\\ k x (case (case [#unConstrData x] #dropList) k))"
N="(\\ _ #headList)"; SIG="(case g [W [#equalsData cre]])"; OUTS=f"(case tx {N})"
V=f"[O {N} [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
DL="[#unIData [#headList dl]]"; ST=f"[#unIData (case [#unConstrData bnd] {N})]"
pay=lambda a,b,v=V,w="w": f"[#constrData {a} [#mkCons {w} [#mkCons {v} [#mkCons [#constrData {b} ex] closed]]]]"
first=lambda x: f"(case [#unConstrData {x}] {N})"
KEY=lambda c,a="kt",b="kt",v=V: f"(case [#unConstrData {c}] (\\ kt [W [#equalsData {pay(a,b,v)}] {OUTS}]))"
def prog(z,w=W,o=O,end="error unit",pre=""): return f"""(let ({pre}W {w} O {o})
[O [O (\\ ins tx cr (case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl nil _ (case [#dropList 6 tx] [O [O (\\ bnd closed _ g
 (case {z} {end}))]]))]]))]))))))]])
"""
def named(s,t,n): return s.replace(t,n).replace("(let (",f"(let ({n} {t} ",1)
D={}
D["ctl"]=prog(f"[(case fs (\\ w ex (case [#equalsData cre {KEY(first('w'))}] #tailList)) [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
# a: one shared opening for both paths, its record chosen by the tag, its reader by the fields
D["fa"]=prog(f"[(case fs (\\ w ex c (case [#equalsData cre {KEY('c')}] #tailList)) (\\ c _ [#lessThanInteger {DL} [#unIData c]])) {first('(case tag [#headList fs] bnd)')} [#unMapData {SIG}]]")
# b: a hit is the element itself; the last argument is the signer found, the award waits for it as [#equalsData KEY]; the payment found is opened for its key
Vb=f"[O {N} [O {N} [W [O (\\ r _ [#equalsData r own])] ins]]]"
Pb=f"[W [#equalsData {pay('tag','tag',Vb)}] {OUTS}]"
Kb=f"(case (case [#unConstrData {first(first(Pb))}] #dropList) (case [#unMapData (case g {N})] (\\ _ #chooseList)))"
D["fb"]=named(prog(f"[(case fs (\\ w ex [#equalsData {Kb}]) (\\ _ (case tag error [#lessThanEqualsInteger {ST} {DL}]))) [W [#equalsData cre] [#headList g]]]",Wh("h"),end="unit"),N,"N")
# c: both paths end in a comparison that waits for a value and must be false; the tag gives the poster's key (only with one redeemer) or the deadline
D["fc"]=prog(f"[(case fs (\\ w ex [#equalsData {KEY(first('w'))}]) [#lessThanEqualsInteger {ST}]) [(case tag (\\ m (case [#tailList [#unMapData m]] error cre)) (\\ _ {DL})) {SIG}]]",end="unit")
# e: the payment is looked for inside the input's test, the value flows straight in
Ke=KEY(first('w'),v="[#headList v]")
D["fe"]=prog(f"[(case fs (\\ w ex [(\\ _ #tailList) [W [O (\\ r res (case [#equalsData r own] false (case res [O (\\ _ v _ (case [#equalsData cre {Ke}] true))])))] ins]]) [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
# g: the signature leaves a verified #headList, used by either path on its own list
D["fg"]=prog(f"(case g (\\ sg rest [(\\ h [(case fs (\\ w ex (case [#equalsData cre {KEY(first('w'))}] #tailList)) [#lessThanInteger [#unIData [h dl]]]) (case tag [#unMapData [h rest]] [#unIData (case [#unConstrData bnd] (\\ _ h))])]) [W [#equalsData cre] sg]]))")
# d: opener by #dropList; the spend's tag drops our reference, which the award opens again
d=f"""(let (N {N} W {W} O {Od})
[O [O (\\ ins tx cr (case [#unConstrData [#headList cr]] (\\ tag fs [O [O [O (\\ cre dl _ _ (case [#dropList 6 tx] [O [O (\\ bnd closed _ g
 (case [(case fs (\\ w ex (case [#equalsData cre {KEY(first('w'))}] #tailList)) [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]] error unit))]]))]] (case cr {N})])))]])
"""
D["fd"]="(let (N (\\ _ #headList) "+d.replace("own",first(f"(case cr {N})"))[len("(let (N (\\ _ #headList) "):].replace(N,"N")
# e2: e with the value taken from the found input's output by the same words as in FIND-10174
Kf=KEY(first('w'),v=f"[O {N} [#headList res]]")
D["fe2"]=prog(f"[(case fs (\\ w ex [(\\ _ #tailList) [W [O (\\ r res (case [#equalsData r own] false (case [#equalsData cre {Kf}] true)))] ins]]) [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
# l: the award's list test inside the input's test too: an empty tail is the hit; the refund ends in its own case
D["fl"]=prog("X").replace("(case X error unit)",f"[(case fs (\\ w ex m [(\\ _ unit) [W [O (\\ r res (case [#equalsData r own] false (case [#equalsData cre {Kf}] [#tailList m])))] ins]]) (\\ n (case [#lessThanEqualsInteger n {DL}] unit))) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
# k: the whole path test sits inside the signature's test, so the search's own case replaces the last one
D["fk"]=prog("X").replace("(case X error unit)",f"(case g (\\ sg rest [(\\ _ unit) [W (\\ k (case [#equalsData cre k] false [(case fs (\\ w ex (case [#equalsData cre {KEY(first('w'))}] #tailList)) [#lessThanInteger {DL}]) (case tag [#unMapData [#headList rest]] {ST})])) sg]]))")
# i: no choice by tag. A refund returns its tag, an award's tag is the empty datum's, "nothing after" is the end of the payment's own list
R1=f"(\\ _ (case [#lessThanEqualsInteger {ST} {DL}] tag))"
pi=f"[#constrData kt [#mkCons w [#mkCons {V} [#mkCons [#constrData tag nil] [#mkCons [#headList closed] ex]]]]]"
D["fi"]=prog(f"[(case fs (\\ w ex (case [#equalsData cre (case [#unConstrData {first('w')}] (\\ kt [W [#equalsData {pi}] {OUTS}]))] #tailList)) {R1}) [#unMapData {SIG}]]")
# the same with tag and "nothing after" sharing the datum slot: the known hole
D["UNSAFE-fi0"]=prog(f"[(case fs (\\ w ex (case [#equalsData cre {KEY(first('w'),'kt','tag')}] #tailList)) {R1}) [#unMapData {SIG}]]")
for n,s in D.items():
    assert s.count("(")==s.count(")") and s.count("[")==s.count("]"),n
    open(n+".src","w").write(s)
