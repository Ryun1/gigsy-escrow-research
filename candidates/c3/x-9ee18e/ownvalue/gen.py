"""Build variants of the live escrow from named parts. python3 gen.py -> *.src"""
import pathlib,re
H=pathlib.Path(__file__).parent
W="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
O="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
P=dict(W=W,O=O,extra="",cred="(case [#unConstrData w] (\\ _ #headList))",start="(case [#unConstrData bnd] (\\ _ #headList))",
 T="[O (\\ r res (case [#equalsData r own] false (constr 1 res)))]",
 V="[O (\\ _ #headList) [W @T ins]]")
MAIN="""(let (W @W O @O@extra)
[O [O (\\ ins tx cr (case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl nil _ (case [#dropList 6 tx] [O [O (\\ bnd closed _ g
 (case [(case fs (\\ w ex (case [#equalsData cre (case [#unConstrData @cred] (\\ kt [W [#equalsData [#constrData kt [#mkCons w [#mkCons @V [#mkCons [#constrData kt ex] closed]]]]] (case tx (\\ _ #headList))]))] #tailList)) [#lessThanInteger [#unIData [#headList dl]]]) [(case tag #unMapData (\\ _ [#unIData @start])) (case g [W [#equalsData cre]])]] error unit))]]))]]))]))))))]])
"""
def make(name,main=MAIN,**kw):
    d=dict(P,**kw); s=main
    while True:
        n=re.sub(r"@([a-zA-Z]+)",lambda m:d[m.group(1)],s)
        if n==s: break
        s=n
    (H/f"{name}.src").write_text(s)
if __name__=="__main__":
    make("ctl")
    make("f1",extra=" F [O (\\ h _ h)]",cred="[F w]",start="[F bnd]")
