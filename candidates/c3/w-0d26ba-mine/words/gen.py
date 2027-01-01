"""gen.py: the unique-find idea in our counter layout, a few versions"""
from pathlib import Path
H=Path(__file__).resolve().parent
J=r"(\ k x (case [#unConstrData x] (\ _ f (case f k))))"
last=r"(case D [J (\ m _ _ (case [#subtractInteger [#unIData m] [#unIData n]] error unit))])"
one=lambda x: f"(case [#tailList [#unMapData [#headList [#dropList 8 T]]]] error {x})"
# hit state = (constr 1 V r): the key record's other fields, the found record's other fields
W1=r"[J (\ key V [(\ z [z z false]) (\ z st l (case l [J (\ a r [z z (case [#equalsData a key] st (case st (constr 1 V r)))])] st))])]"
out=rf"(case [W o [#unListData (case T (\ _ #headList))]] error (\ V2 r2 (case V2 (\ val _ (case r2 (\ v D (case [#equalsData v val] error {last})))))))"
def put(n,s): (H/f"{n}.src").write_text(s+"\n")
inn=r"(case [W (case q (\ _ #headList)) [#unListData ins]] error (\ V r (case V [J (\ n _ _ (case r (\ o _ OUT)))])))"
put("ct-uf1", f"[(\\ J [(\\ W [J [J (\\ ins T q {one(inn.replace('OUT',out))})]]) {W1}]) {J}]")
# hit state = a function: (\ k (case r (case V k))), a second hit gives it false... kept as constr with the four things a continuation wants
W2=r"[J (\ key V [(\ z [z z false]) (\ z st l (case l [J (\ a r [z z (case [#equalsData a key] st (case st (\ k (case r (case V k)))))])] st))])]"
# mixed: our search for the inputs with the state only where it's needed is what W01 does already
# only the outputs' uniqueness by state, with a constr of three: V, r, rest is iamwilco's posted one
