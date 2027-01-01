"""Structures for the own-value lookup. AW = award, a function of w ex, then the map (tag 0)."""
from gen import make,W,O
HEAD="""(let (W @W O @O N (\\ _ #headList))
[O [O (\\ ins tx cr (case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl nil _ (case [#dropList 6 tx] [O [O (\\ bnd closed _ g
 """
TAIL=""")]]))]]))]))))))]])
"""
BODY="(case [(case fs @AW [#lessThanInteger [#unIData [#headList dl]]]) [(case tag #unMapData (\\ _ [#unIData @start])) @SIG]] error unit)"
WN="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h (case [test h] (\\ t (case t [s s])) N))]))"
HN="""(let (N (\\ _ #headList) W @W O @O)
"""
M=HN+HEAD.split("\n",1)[1]+BODY+TAIL
SIG="(case g [W [#equalsData cre]])"
CRED="(case [#unConstrData w] N)"; START="(case [#unConstrData bnd] N)"
PAY="[#constrData kt [#mkCons w [#mkCons @V [#mkCons [#constrData kt ex] closed]]]]"
OUTS="(case tx N)"
b=dict(main=M,cred=CRED,start=START,SIG=SIG,PAY=PAY,OUTS=OUTS)
def go(name,**k): make(name,**{**b,**k})
AWk="(\\ w ex (case [#equalsData cre (case [#unConstrData @cred] (\\ kt @KEY))] #tailList))"
if __name__=="__main__":
    go("n9c",AW=AWk,KEY="[W [#equalsData @PAY] @OUTS]",V="[O N [W @T ins]]")
    # A: the inputs' search is the outside one and hands over the key; the outputs' search is inside its hit
    A=dict(AW=AWk,KEY="[W @TT ins]",V="[O N [#headList res]]",
       TT="[O (\\ r res (case [#equalsData r own] false [(\\ _ true) [W [#equalsData @PAY] @OUTS]]))]")
    go("a1",W=WN,**A)
    # A2: 'true' is made by reading the key inside: the poster test in the hit, outer result thrown at N
    go("a2",W=WN,AW="(\\ w ex [(\\ _ #tailList) [W [O (\\ r res (case [#equalsData r own] false (case [#equalsData cre (case [#unConstrData @cred] (\\ kt [W [#equalsData @PAY] @OUTS]))] true)))] ins]])",V="[O N [#headList res]]")
    # B: 'true' is the proof of one redeemer; the outer #headList reads the key
    go("b1",W=WN,AW="(\\ w ex m (case [#equalsData cre (case [#unConstrData @cred] (\\ kt [W @TT ins]))] nil2))".replace("nil2","true"),V="[O N [#headList res]]",
       TT="[O (\\ r res (case [#equalsData r own] false (case m [(\\ _ _ #nullList) [W [#equalsData @PAY] @OUTS]])))]")
    # C: the search hands over the element; N eats it where it isn't wanted
    Wh="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) h))]))"
    go("c1",W=Wh,AW=AWk,KEY="[N [W [#equalsData @PAY] @OUTS]]",V="[O N [O N [W [O (\\ r _ [#equalsData r own])] ins]]]",
       SIG="(case g (\\ s [N [W [#equalsData cre] s]]))")
    # E: searches answer true; everything asks by case
    Wt="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) true))]))"
    go("e1",W=Wt,AW="(\\ w ex (case [#equalsData cre (case [#unConstrData @cred] (\\ kt kl (case [W @TT ins] error [#headList kl])))] #tailList))",
       V="[O N [#headList res]]",TT="[O (\\ r res (case [#equalsData r own] false [W [#equalsData @PAY] @OUTS]))]",
       SIG="(case g (\\ s r (case [W [#equalsData cre] s] error [#headList r])))")
    # F: W searches by a key; the input has its own loop, the knot shared
    go("k1",main=M.replace("W @W","P (\\ p [p p]) W @W"),W="(\\ key raw (case [#unListData raw] [P (\\ s h t (case [#equalsData key h] (case t [s s]) #headList))]))",
       AW=AWk,KEY="[W @PAY @OUTS]",SIG="(case g [W cre])",
       V="[O N (case [#unListData ins] [P (\\ s [O (\\ r res t (case [#equalsData r own] (case t [s s]) [#headList res]))])])]")
    # G: the outputs' search outside, its test opens the output: address by equality, the rest as a record against own value
    go("g1",AW=AWk,V="[O N [W @T ins]]",
       KEY="[W [O (\\ a rest (case [#equalsData a w] false [#equalsData [#constrData kt rest] [#constrData kt [#mkCons @V [#mkCons [#constrData kt ex] closed]]]]))] @OUTS]")
    # H: own reference from the map's only entry
    go("h1",main=M.replace("own opt _","_ opt _"),AW="(\\ w ex m (case [#equalsData cre (case [#unConstrData @cred] (\\ kt @KEY))] [#tailList m]))",
       KEY="[W [#equalsData @PAY] @OUTS]",V="[O N [W @T ins]]",T="(let (own (case [#unConstrData [#fstPair [#headList m]]] N)) [O (\\ r res (case [#equalsData r own] false (constr 1 res)))])")
