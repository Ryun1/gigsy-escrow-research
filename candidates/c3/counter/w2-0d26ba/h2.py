from h1 import *
import h1
base=lay()
V={}
# the option's field picked instead of the datum's
V['Z_n']=lay(m="(case D [J (\\ m _ _ m)])",n=f"[#unIData [J {CL} p]]",K1h="(\\ p _ o _ _ {})")
# heads picked: info, outputs
V['Z_I']=lay(m="(case D [J (\\ m _ _ m)])",I=f"(case [#tailList q] {CL})")
V['Z_O']=lay(m="(case D [J (\\ m _ _ m)])",outs=f"(case [#tailList T] {CL})")
# our value picked in the search itself (a hit opens V through the map)
V['Z_V']=lay(m="(case D [J (\\ m _ _ m)])").replace('[(\\ J','[(\\ J',1)
# search takes k before the record, no G
WK="(\\ k [J (\\ key V [(\\ z [z z]) (\\ z l (case l [J (\\ a r (case [#equalsData a key] [z z] (case r (case V k))))] k))])])"
s=base.replace(WD,WK).replace("[W (case q (\\ _ #headList)) [J (\\ n","[W [J (\\ n").replace("[#unListData ins]]","(case q (\\ _ #headList)) [#unListData ins]]")
s=s.replace("[(\\ G [G (\\ val","[W (\\ val").replace("[G unit]","[W unit o]").replace("[#unListData (case T (\\ _ #headList))]]) [W o]]","o [#unListData (case T (\\ _ #headList))]]")
V['Z_kfirst']=s
SND="(\\ k x (case [#sndPair [#unConstrData x]] k))"
V['Z_snd']=base.replace(J,SND)
del V['Z_V']
for n,x in V.items(): price(n,x)
