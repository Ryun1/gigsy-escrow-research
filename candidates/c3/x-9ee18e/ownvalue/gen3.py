"""Payment tail [no datum, no script] taken whole from the lower bound's fields (right only without a start), and an early lookup."""
from gen2 import go,M,AWk
from gen import make
m=M.replace("[O [O (\\ bnd closed _ g","[O (\\ low _ g (case [#unConstrData low] (\\ _ lf").replace("error unit)","error unit)))",1).replace("]])))]])))","@@")
# close: one O less, one case and lambda more
B=M.split("(case [#dropList 6 tx] ")[0]
CASE="(case [(case fs @AW [#lessThanInteger [#unIData [#headList dl]]]) [(case tag #unMapData (\\ _ [#unIData @start])) @SIG]] error unit)"
END=")]]))]))))))]])\n"
def n(name,pay,pre="",post=""):
    main=B+"(case [#dropList 6 tx] [O (\\ low _ g (case [#unConstrData low] (\\ _ lf "+CASE+")))])"+END
    go(name,main=main,AW=AWk,KEY="[W [#equalsData "+pay+"] @OUTS]",V="[O N [W @T ins]]",start="(case [#unConstrData [#headList lf]] N)")
n("UNSAFE-n1","[#constrData kt [#mkCons w [#mkCons @V lf]]]")
n("n2","[#constrData kt [#mkCons w [#mkCons @V [#mkCons [#constrData kt ex] [#tailList lf]]]]]")
# L: own value fetched for both paths as soon as the own reference is known
L=M.replace("own opt _ ","own opt _ ((V)) ")
l=M.replace("(\\ own opt _ (case opt","(\\ own opt _ (let (v [W @T ins]) (case opt").replace("))]))))))]])",")))]))))))]])",1)
go("UNSAFE-l1",main=l,AW=AWk,KEY="[W [#equalsData @PAY] @OUTS]",V="[O N v]")
# n3, n4: the live frame with the lower bound's kind in the datum slot; n4 also proves nothing after the winner
from gen import MAIN
make("UNSAFE-n3",MAIN.replace("[#constrData kt ex]","bnd"))
n4=MAIN.replace("[#constrData kt ex]","bnd").replace("(\\ w ex (case [#equalsData cre","(\\ w ex (case (case ex error [#equalsData cre").replace("(case tx (\\ _ #headList))]))]","(case tx (\\ _ #headList))]))])")
make("UNSAFE-n4",n4)
