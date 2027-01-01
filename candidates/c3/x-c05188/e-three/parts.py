"""parts.py: the parts of d6b and two-a with their hand-written spellings; the first is the one in use"""
from share import *
CRED=r"(case [#unConstrData w] (\ _ #headList))"
KT=lambda c: rf"(case [#unConstrData {c}] (\ kt @pay))"
common=dict(
 W=[r"(\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))"],
 O=[r"(\ k x (case [#unConstrData x] (\ _ fs (case fs k))))"],
 ctx=[r"[O [O (\ ins tx cr @a)]]", r"[O (\ t cr [O (\ ins tx @a) t])]", r"(\ c [O [O (\ ins tx cr @a)] c])"],
 red=[r"(case cr (\ red (case [#unConstrData red] (\ tag fs more (case more @b)))))", r"(case cr (\ red more (case [#unConstrData red] (\ tag fs (case more @b)))))",
      r"(case cr (\ red more (case more (\ i _ (case [#unConstrData red] (\ tag fs [@b i]))))))"],
 info=[r"[O (\ own opt _ (case opt @c))]", r"[O (\ own opt (case opt @c4))]", r"(\ i _ [O (\ own opt (case opt @c)) i])"],
 dat=[r"[O [O (\ cre dl nil _ @d)]]", r"[O (\ d nil _ [O (\ cre dl @d) d])]", r"[O (\ d _ _ (case [#unConstrData d] (\ _ l (case l (\ cre dl @d)))))]"],
 rng=[r"(case [#dropList 6 tx] [O [O (\ bnd closed _ g @e)]])", r"(case [#dropList 6 tx] (\ r g [O [O (\ bnd closed _ @e)] r]))"],
 sig=[r"(case g [W [#equalsData cre]])", r"(case g (\ s r [W [#equalsData cre] s r]))"],
 val=[r"[O (\ _ #headList) [W [O (\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]",
      r"[W [O (\ r res (case [#equalsData r own] false (case res [O (\ _ v _ (constr 1 v))])))] ins]"],
 pay=[r"[W [#equalsData [#constrData kt [#mkCons w [#mkCons @Val [#mkCons [#constrData kt ex] closed]]]]] (case tx (\ _ #headList))]"],
)
START=r"[#unIData (case [#unConstrData bnd] (\ _ #headList))]"
LS=[rf"[#lessThanEqualsInteger {START}]", r"[#lessThanEqualsInteger [O (\ s _ [#unIData s]) bnd]]", r"[O (\ s _ [#lessThanEqualsInteger [#unIData s]]) bnd]"]
AW=[rf"(\ w ex [#equalsData {KT(CRED)}])", rf"(\ w ex [#equalsData [O (\ c _ {KT('c')}) w]])"]
R6=[r"(case [(case tag #tailList (\ _ dl)) [#unMapData @Sig]] (\ d _ [#unIData d]) cre)", r"(case (case [#unMapData @Sig] (case tag (\ _ t t) (\ _ _ dl))) (\ d _ [#unIData d]) cre)",
    r"(case [(case tag (\ m (case m (\ _ t t))) (\ _ dl)) [#unMapData @Sig]] (\ d _ [#unIData d]) cre)"]
d6b=dict(common, end=["(case [(case fs @aw @Ls) @Right] unit)"], aw=AW, ls=LS, right=R6)
PK=r"[O (case [#unMapData m] (\ _ #chooseList)) w]"
two=dict(common, end=[r"(case [(\ m [(case tag [#equalsData cre] @Ls) (case fs @aw @Dl)]) @Sig] unit)"],
 ls=LS, dl=[r"[#unIData [#headList dl]]", r"(case dl (\ d _ [#unIData d]))"], aw=[rf"(\ w ex {KT(PK)})", rf"(\ w ex [O (\ c _ {KT('c')}) [O (case [#unMapData m] (\ _ #chooseList)) w]])"])
twob=dict(two, end=[r"(case [(\ m [(case fs @aw @Ls) (case tag cre @Dl)]) @Sig] unit)"], aw=[rf"(\ w ex [#equalsData {KT(PK)}])"])
inside=dict(d6b, dat=[r"(case opt [O [O (\ cre dl nil _ @Right)]])"], info=[r"[O (\ own opt _ @c)]"])
