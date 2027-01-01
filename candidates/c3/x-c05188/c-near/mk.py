"""mk.py: writes the programs of c-near (near misses e7746, e7756, t1, r967 taken apart and crossed)"""
from pathlib import Path
H=Path(__file__).resolve().parent
J=r"(\ k x (case [#unConstrData x] (\ _ f (case f k))))"
M="[#unMapData [#headList [#dropList 8 T]]]"
MT=lambda t: f"[#unMapData (case [#dropList 8 T] [#ifThenElse {t}])]"
PICK=lambda m=M: rf"(case {m} (\ _ #chooseList))"
OUTS=r"[#unListData (case T (\ _ #headList))]"; INS="[#unListData ins]"
KN=r"(\ z [z z])"
W=rf"[J (\ key V _ k [{KN} (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) (case V k)))] k))])]"
Wx=rf"[J (\ key V _ (case V (\ v _ k [{KN} (\ z l (case l [J (\ a (case [#equalsData key a] (\ _ [z z]) [k v]))] k))])))]"
Wo=rf"[J (\ key V k [{KN} (\ z l (case l [J (\ a r (case [#equalsData key a] [z z] (case r (case V k))))] k))])]"
# k first: the leftover [] of the record and the fields of a missed element are the same unread argument s
Wk=rf"(\ k [J (\ key V [{KN} (\ z s l (case l [J (\ a (case [#equalsData key a] [z z] (case V k)))] k))])])"
DAT=r"(case [#unConstrData %s] (\ _ #headList))"
sub=lambda m,n="[#unIData n]": f"[#subtractInteger [#unIData {m}] {n}]"
IN="(case [#tailList q] W)"; INo=r"[W (case q (\ _ #headList))]"
prog=lambda w,body: rf"[(\ J [J [J (\ ins T q [(\ W {body}) {w}])]]) {J}]"
end=lambda x: f"(case {x} error unit)"
VAL=r"(case R (\ w (case [#equalsData w v] error #headList)))"
T="[#equalsData v w]"
h1=lambda b,sk="n _ _ r _": rf"[J (\ {sk} {b})]"
P={}
tail=lambda diff,k,m=M: rf"(case {m} (\ _ (case {diff} error {k})))"
S=lambda h2,s="(case r W)": rf"[(\ S [S {h2} {OUTS}]) {s}]"
def add(n,w,b): P[n]=prog(w,b)
# value test as the pick of the redeemers' head
add("ite-head-twice",W,end(f"[{IN} {h1(S(rf'(\ v _ R {tail(sub(DAT%rf'(case R (\ _ #headList))'),'S',MT('[#equalsData v [#headList R]]'))})'))} {INS}]"))
K=lambda t: rf"[J (\ m _ _ {tail(sub('m'),'S',MT(t))})]"
add("ite-open-rest",W,end(f"[{IN} {h1(S(rf'(\ v _ R (case R (\ w D (case D {K(T)}))))'))} {INS}]"))
add("ite-open-rest-o",Wo,end(f"[{INo} {h1(S(rf'(\ v _ w D (case D {K(T)}))','[W o]'),'n _ _ o _ _')} {INS}]"))
# value test as the pick of the opener on the new datum
JI=r"[J [#ifThenElse %s] %s]"
add("ite-opener",W,end(f"[{IN} {h1(S(rf'(\ v _ R {tail(sub(JI%(chr(91)+chr(35)+'equalsData v [#headList R]]',rf'(case R (\ _ #headList))')),'S')})'))} {INS}]"))
# crosses
add("t1-tail",Wx,end(f"[{IN} {h1(S(rf'(\ v R {tail(sub(DAT%VAL),'S')})'),'n _ r _')} {INS}]"))
add("r967-tail",Wo,end(f"[{INo} {h1(S(rf'(\ v _ w D {tail(sub(DAT%f'(case {T} error [#headList D])'),'S')})','[W o]'),'n _ _ o _ _')} {INS}]"))
# redeemers' tail as one more list for the shared search
add("tail-walked",W,rf"(case (case {M} (\ _ [{IN} {h1(S(rf'(\ v _ R [S [S {sub(DAT%VAL)}]])'))} {INS}])) error unit)")
# k first, search written twice
IK=lambda b: rf"(case [#tailList q] [W {b}])"
two=lambda h2: rf"[(case r [W {h2}]) {OUTS}]"
add("kfirst-pick-opener",Wk,end(f"[{IK(h1(two(rf'(\ v _ R (case r [W {sub(f'[J {PICK()} {VAL}]')}]))')))} {INS}]"))
add("kfirst-tail",Wk,end(f"[{IK(h1(two(rf'(\ v _ R (case {M} (\ _ e (case {sub(DAT%VAL)} error (case r [W e])))))')))} {INS}]"))
add("kfirst-name",Wk,end(f"[{IK(h1(rf'[(\ S [S (\ v _ R [S {sub(f'[J {PICK()} {VAL}]')}]) {OUTS}]) (\ k (case r [W k]))]'))} {INS}]"))
for n,s in P.items(): (H/f"{n}.src").write_text(s+"\n")
