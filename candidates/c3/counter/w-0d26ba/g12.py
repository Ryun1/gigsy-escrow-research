import g
g.OK=g.OK[:60]
from g import *
from g11 import cw,J
R="[#unMapData [#headList [#dropList 8 T]]]"
SND="(\\ k x (case [#sndPair [#unConstrData x]] k))"
def n1(outs="[#unListData (case T (\\ _ #headList))]",k3="(\\ _ [G unit])",hl=0,j=J,W=None):
    W=W or "[J (\\ key V k [(\\ z [z z]) (\\ z l (case l [J (\\ a r (case [#equalsData a key] [z z] (case r (case V k))))] k))])]"
    K2=f"(\\ val _ v D (case [#equalsData v val] error (case D [J (\\ m _ _ (case [#subtractInteger [#unIData m] [#unIData n]] error [G {k3}]))])))"
    K1=f"[J (\\ n _ _ o _ _ [(\\ G [G {K2} {outs}]) [W o]])]"
    b=f"[J [J (\\ ins T q (case {R} [W (case q (\\ _ #headList)) {K1} [#unListData ins]]))]]"
    return let(let(b,"W",W),"J",j)
if __name__=='__main__':
    price("X1",n1()); price("X1snd",n1(j=SND)); price("W0snd",cw(0,1).replace(J,SND))
