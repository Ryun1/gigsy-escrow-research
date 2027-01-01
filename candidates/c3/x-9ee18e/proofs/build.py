import re
W="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
O="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
SIG="(case g [W [#equalsData cre]])"
V="[O (\\ _ #headList) [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
def EQ(outer,a,b): return f"[#equalsData cre (case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt [W [#equalsData [#constrData {outer} [#mkCons w [#mkCons {V} [#mkCons [#constrData {a} {b}] closed]]]]] (case tx (\\ _ #headList))]))]"
LE="[#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]]"; LT="[#lessThanInteger [#unIData [#headList dl]] [#unIData s]]"
def prog(body): return f"""(let (W {W} O {O})
[O [O (\\ ins tx cr (case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl nil _ (case [#dropList 6 tx] [O [O (\\ bnd closed _ g
 (case {body} error unit))]]))]]))]))))))]])
"""
D={
"UNSAFE-1466": f"[(case fs (\\ w ex (case {EQ('kt','tag','ex')} #tailList)) (\\ _ [O (\\ s _ (case {LE} tag)) bnd])) [#unMapData {SIG}]]",
"early-w": f"[(case [#unMapData {SIG}] (\\ _ (case fs (\\ w (case {EQ('kt','tag','nil')} #chooseList)) (\\ _ [O (\\ s _ (case {LE} tag))])))) bnd]",
"n4": f"[(case fs (\\ w ex (case {EQ('kt','kt','ex')} #tailList)) [O (\\ s _ {LT})]) [(case tag #unMapData (\\ _ bnd)) {SIG}]]",
"UNSAFE-iii-fs": f"[(case tag (case fs (\\ w ex (case {EQ('kt','tag','ex')} #tailList))) (\\ _ [O (\\ s _ {LT}) bnd])) [#unMapData {SIG}]]",
"UNSAFE-1448-T": f"[(case fs (\\ w ex (case {EQ('kt','tag','ex')} #tailList)) (\\ _ [O (\\ s _ {LT}) bnd])) [#unMapData {SIG}]]",
}
if __name__=="__main__":
    for n,b in D.items(): open(n+".src","w").write(prog(b))
