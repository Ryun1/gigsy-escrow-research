# builds variants from pieces
O=r"(\ k x (case [#unConstrData x] (\ t f (case f k))))"
S=r"(\ q raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [q h] (case t [s s]) %s))]))"
K="[#unListData (data 82d87980d87a80)]"
def top(body,hit="h",O=O): return rf"[(\ O [(\ S [O [O (\ in t1 r (case r (\ red i (case i [O (\ ref jd _ (case jd [O [O (\ c ds _ _ {body})]])))])))]]) {S%hit}]) {O}]"
def T7(b): return rf"(case [#dropList 6 t1] (\ time u (case u (\ sigs v {b}))))"
LTE="[#lessThanEqualsInteger [#unIData s] [#unIData [#headList ds]]]"
L="[#tailList [#unMapData [#headList v]]]"
outs="[#headList [#tailList t1]]"
CS="[S [#equalsData c] sigs]"
def pay(v): return rf"[#constrData tag [#mkCons w [#mkCons {v} {K}]]]"
G2=r"[(\ G [G [G [S [O (\ a b [#equalsData ref a])] in]]]) [O (\ _ b [#headList b])]]"
def F(slot): return rf"(case [#unConstrData y] (\ t ks [(case tag (case t #equalsData) (\ s _ {LTE})) [#headList ks] {slot}]))"
P={}
# a2: a1 with the last choice made by the redeemer's tag
aw=rf"(case rest error (case {L} error [S [#equalsData {pay(G2)}] {outs}]))"
P["a2"]=top(T7(rf"(case [#unConstrData red] (\ tag fs (case [O [O (\ y _ _ {F(CS)})] (case fs (\ w rest {aw}) time)] unit)))"))
aw3=rf"(case rest error (case {L} error [O (\ _ b (case b [O (\ _ vs _ [S [#equalsData {pay('[#headList vs]')}] {outs}])])) [S [O (\ a b [#equalsData ref a])] in]]))"
P["a3"]=top(T7(rf"(case [#unConstrData red] (\ tag fs (case [O [O (\ y _ _ {F(CS)})] (case fs (\ w rest {aw3}) time)] unit)))"))
# b: payment search inside the input search; leftover list is the "true"
nest=rf"(case {L} error [(\ _ rest) [S [#equalsData {pay('[#headList vs]')}] {outs}]])"
Sin=rf"[S [O (\ a b (case [#equalsData ref a] false (case b [O (\ _ vs _ {nest})])))] in]"
P["b1"]=top(T7(rf"(case [#unConstrData red] (\ tag fs (case [O [O (\ y _ _ {F(CS)})] (case fs (\ w rest [(\ _ red) {Sin}]) time)] unit)))"))
P["b2"]=top(T7(rf"(case [#unConstrData red] (\ tag fs (case [O (\ y _ {F(CS)}) (case fs (\ w rest [(\ _ w) {Sin}]) [O (\ a _ a) time])] unit)))"))
# c: searches only say yes; chain from the redeemer or the range
nest2=rf"(case rest error (case {L} error [S [#equalsData {pay('[#headList vs]')}] {outs}]))"
Sin2=Sin.replace(nest,nest2)
P["c1"]=top(T7(rf"(case [#unConstrData red] (\ tag fs [(\ ok (case (case [O [O (\ y _ _ (case [#unConstrData y] (\ t ks [(case t [#equalsData c] (\ s {LTE})) [#headList ks]])))] (case tag red time)] (case fs (\ w rest {Sin2}) ok)) error unit)) {CS}]))"),"true")
for n,s in P.items(): open(f"/Users/xxxx/auto-research/gigsy-escrow-research/candidates/z1/{n}.src","w").write(s+"\n")
def F2(tagged=True): return rf"(case [#unConstrData y] (\ t ks [(case tag (case t [#equalsData c]) (\ s {LTE})) [#headList ks]]))"
nest3=rf"(case {L} error (case [S [#equalsData {pay('[#headList vs]')}] {outs}] rest))"
Sin3=Sin.replace(nest,nest3)
P["b3"]=top(T7(rf"(case [#unConstrData red] (\ tag fs (case [O [O (\ y _ _ {F2()})] (case fs (\ w rest (case {Sin3} red)) time)] {CS})))"),"unit")
P["b4"]=top(T7(rf"(case [#unConstrData red] (\ tag fs (case [O (\ y _ {F2()}) (case fs (\ w rest (case {Sin3} w)) [O (\ a _ a) time])] {CS})))"),"unit")
for n,s in P.items(): open(f"/Users/xxxx/auto-research/gigsy-escrow-research/candidates/z1/{n}.src","w").write(s+"\n")
RR=rf"[O (\ s _ {LTE})]"
F3=rf"[(case tag [#equalsData c] {RR}) [#headList (case [#unConstrData y] #dropList)]]"
P["d0"]=top(T7(rf"(case [#unConstrData red] (\ tag fs (case [O (\ y _ {F3}) (case fs (\ w rest (case {Sin3} w)) (case tag error time))] {CS})))"),"unit")
def save():
    for n,s in P.items(): open(f"/Users/xxxx/auto-research/gigsy-escrow-research/candidates/z1/{n}.src","w").write(s+"\n")
save()
# e: every search is a case branch: a hit swallows the rest of the record's list
Lu="[#tailList [#unMapData [#headList [#tailList u]]]]"
CSu="(case u [S [#equalsData c]])"
def T7u(b): return rf"(case [#dropList 6 t1] (\ time u {b}))"
def So(p): return rf"(case [#tailList t1] [S [#equalsData {p}]])"
nest4=rf"(case {Lu} error (case {So(pay('[#headList vs]'))} rest))"
def Sinx(n,d): return rf"[S [O (\ a b (case [#equalsData ref a] false (case b [O (\ _ vs _ {n})])))] in {d}]"
P["e0"]=top(T7u(rf"(case [#unConstrData red] (\ tag fs (case [O (\ y _ {F3}) (case fs (\ w rest (case {Sinx(nest4,'unit')} w)) (case tag error time))] {CSu})))"),r"(\ _ unit)")
save()
def Siny(n): return rf"[S [O (\ a b (case [#equalsData ref a] false (case b [O (\ _ vs _ {n})])))] in]"
P["f0"]=top(T7u(rf"(case [#unConstrData red] (\ tag fs (case [O (\ y _ {F3}) (case fs (\ w rest [(\ _ w) {Siny(nest4)}]) (case tag error time))] {CSu})))"),r"(\ _ unit)")
save()
# g: a hit gives back the argument that waited: [S q raw z] = z
def sig(b): return rf"(case [#dropList 6 t1] (\ time u (case (case u [S [#equalsData c]]) (\ reds _ {b}))))"
Lr="[#tailList [#unMapData reds]]"
nest5=rf"(case {Lr} error [(\ _ rest) {So(pay('[#headList vs]'))}])"
P["g0"]=top(sig(rf"(case [#unConstrData red] (\ tag fs (case [O (\ y _ {F3}) (case fs (\ w rest [{Siny(nest5)} w]) (case tag error time))] unit)))"),r"(\ z z)")
save()
# h: the winner's leftover list waits through the input search and is the award's answer; the tag is the refund's answer
Z="[#headList (case [#unConstrData y] #dropList)]"
KEY=rf"[O (\ y _ [#equalsData c {Z}]) w]"
def qin(n): return rf"[O (\ a b (case [#equalsData ref a] false (case b [O (\ _ vs _ {n})])))]"
P1=pay('[#headList vs]')
nest6=rf"(case {KEY} [(\ _ {Lr}) {So(P1)}])"
RF=rf"[O [O [O (\ s _ _ _ (case {LTE} tag))]] time]"
II=r"(\ z z)"
P["h0"]=top(sig(rf"(case [#unConstrData red] (\ tag fs (case (case fs (\ w [S {qin(nest6)} in]) {RF}) error unit)))"),II)
nest7=rf"[(\ _ {Lr}) {So(P1)}]"
P["h1"]=top(sig(rf"(case [#unConstrData red] (\ tag fs (case (case fs (\ w (case {KEY} [S {qin(nest7)} in])) {RF}) error unit)))"),II)
save()
# j: a named "first field", for the three steps to the start time and the one to the credential
def topF(body,hit=II): return top(body,hit).replace(r"[(\ S [O [O",r"[(\ S [(\ F [O [O",1).replace("]])))])))]])","]])))])))]]) [O (\\ a _ a)]])",1)
Zf="[#headList (case [#unConstrData [F w]] #dropList)]"
KEYf=rf"[#equalsData c {Zf}]"
RFf="(case [#lessThanEqualsInteger [#unIData [F [F [F time]]]] [#unIData [#headList ds]]] tag)"
def j(key,rf,nest): return topF(sig(rf"(case [#unConstrData red] (\ tag fs (case (case fs (\ w (case {key} [S {qin(nest)} in])) {rf}) error unit)))"))
P["j0"]=j(KEYf,RFf,nest7)
P["j1"]=topF(sig(rf"(case [#unConstrData red] (\ tag fs (case (case fs (\ w [S {qin(rf'(case {KEYf} {nest7})')} in]) {RFf}) error unit)))"))
save()
# k: a bare headList as the opener's continuation reads the second field
V=r"[O (\ _ #headList) [#headList b]]"
def qk(n): return rf"[O (\ a b (case [#equalsData ref a] false {n}))]"
nestk=rf"[(\ _ {Lr}) {So(pay(V))}]"
P["k0"]=topF(sig(rf"(case [#unConstrData red] (\ tag fs (case (case fs (\ w (case {KEYf} [S {qk(nestk)} in])) {RFf}) error unit)))"))
save()
P["k1"]=topF(sig(rf"(case [#unConstrData red] (\ tag fs (case (case fs (\ w [S {qk(nestk)} (case {KEYf} in)]) {RFf}) error unit)))"))
nestk2=rf"[(\ _ {Lr}) {So(pay(V))}]"
P["k2"]=topF(sig(rf"(case [#unConstrData red] (\ tag fs (case (case fs (\ w [S {qk(rf'(case {KEYf} {nestk})')} in]) {RFf}) error unit)))"))
P["k3"]=topF(sig(rf"(case [#unConstrData red] (\ tag fs (case (case fs (\ w [S {qk(nestk.replace(Lr,f'(case {KEYf} {Lr})'))} in]) {RFf}) error unit)))"))
save()
