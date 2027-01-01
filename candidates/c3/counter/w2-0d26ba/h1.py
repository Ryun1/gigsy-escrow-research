import sys; sys.path.insert(0,'../w-0d26ba')
import g; from pathlib import Path
g.HERE=Path(__file__).resolve().parent; g.OK=g.OK[:60]
from g import *
J="(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))"
R="[#unMapData [#headList [#dropList 8 T]]]"; CL=f"(case {R} (\\ _ #chooseList))"
WD="[J (\\ key V k [(\\ z [z z]) (\\ z l (case l [J (\\ a r (case [#equalsData a key] [z z] (case r (case V k))))] k))])]"
def lay(m=f"[J {CL} [#headList D]]",outs="(case T (\\ _ #headList))",I="(case q (\\ _ #headList))",k1="G",n="[#unIData n]",K1h="[J (\\ n _ _ o _ _ {})]"):
    K2=lambda g:f"(\\ val _ v D (case [#equalsData v val] error (case [#subtractInteger [#unIData {m}] {n}] error [{g} unit])))"
    s2=let(f"[G {K2('G')} [#unListData {outs}]]","G","[W o]") if k1=="G" else f"[W o {K2('W o')} [#unListData {outs}]]"
    b=f"[J [J (\\ ins T q [W {I} {K1h.replace('{}',s2)} [#unListData ins]])]]"
    return let(let(b,"W",WD),"J",J)
V=dict(Y1=lay(), Y1o=lay(k1="o"),
 Y2=lay(m="[#headList [#sndPair [#unConstrData (case D "+CL+")]]]"),   # picks the datum itself
 Y3=lay(m="(case [#unConstrData [#headList D]] (\\ _ f (case f "+CL+")))"))
if __name__=='__main__':
    for n,s in V.items(): price(n,s)
