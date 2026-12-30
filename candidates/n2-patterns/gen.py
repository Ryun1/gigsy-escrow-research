"""Variants built on one opener: op k x = case (fields of x) k. op nests: [op [op K]] x = K a r R."""
import sys
F0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"
F1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
OPS={"snd":"(\\ k x (case [#sndPair [#unConstrData x]] k))","case":"(\\ k x (case [#unConstrData x] (\\ _ l (case l k))))"}
def find(cmp="[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]]"):
    return "(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case (case c "+cmp+" unit) z)) (case t [s s])] (case c [f1 h] v)))])"
def prog(op="snd",f0="op",f1="op",out="op",pur="f",dat="let"):
    A="[op (\\ a _ a)]" if f0=="op" else F0
    B="[op (\\ _ #headList)]" if f1=="op" else F1
    O={"op":"[op (\\ a q (case [funded [ada [#unValueData [#headList q]]]] red a))]","f":"(\\ o (case [funded [ada [#unValueData [f1 o]]]] red [f0 o]))"}[out]
    ref={"f":"[f0 purpose]","op":"ref"}[pur]; some={"f":"[f1 purpose]","op":"[#headList r]"}[pur]; fb={"f":"purpose","op":"ref"}[pur]
    pk,dl={"let":("[f0 datum]","[f1 datum]"),"op":("pk","[#headList dr]"),"nest":("pk","[#headList dr]")}[dat]
    body=f"""(let (funded [#lessThanEqualsInteger [ada [#unValueData [f1 [find f0 {ref} false inputs ins]]]]])
      (case [#equalsData [f0 (case (case tag [#tailList ins] [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData {dl}]])
         (case fields [find {O}] {fb}))] [#constrData tag [#mkCons (case signers [find (\\ x x) {pk} true]) nil]]] unit))"""
    body=f"(case [#dropList 6 ins] (\\ range signers {body}))"
    if dat=="let": body=f"(let (datum [f0 {some}]) {body})"
    if dat=="op": body=f"[op (\\ pk dr {body}) [f0 {some}]]"
    if dat=="nest": body=f"(\\ nil (case r [op [op (\\ pk dr _ _ {body})]]))" if False else f"[op [op (\\ pk dr _ {body})] {some} unit]" if False else f"[op [op (\\ pk dr _ {body})] {some}]"
    body=f"(case [#unConstrData red] (\\ tag fields {body}))"
    body=f"(case more (\\ purpose nil {body}))" if pur=="f" else f"(case more [op (\\ ref r nil {body})])"
    return f"(let (op {OPS[op]} f0 {A} f1 {B} find {find()}) [op [op (\\ inputs ins rem (case rem (\\ red more (let (ada [#lookupCoin $ $]) {body}))))]])"
if __name__=="__main__":
    import itertools; sys.path[:0]=["../../lab","../auto"]; import cost,uplc
    out=[]
    for c in itertools.product(["snd","case"],["op","d"],["op","d"],["op","f"],["f","op"],["let","op","nest"]):
        s=prog(*c); open("tmp.src","w").write(s); r=cost.score(cost.load("tmp.src")); out.append((r["award"],r["bytes"],r["bits"],round(r["steps"]),c))
    out.sort(); [print(*x) for x in out[:12]]; print(out[-1]); open("g1.src","w").write(prog(*out[0][4]))
