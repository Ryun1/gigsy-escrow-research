import g
g.OK=g.OK[:60]
from g import *
from g5 import SEARCH,OUTS,INS,T,I,HIT
from g6 import OP2
from g7 import lay
SND="(\\ k x (case [#sndPair [#unConstrData x]] k))"
NUM="[op (\\ n _ _ [#unIData n])]"
inl="(\\ x (case [#unConstrData x] (\\ _ f (case f "+HIT+"))))"
V={}
V['S_snd']=lay(op=SND)
V['S_loopin']=lay(search=SEARCH.replace(f"[op {HIT}]",inl))
V['S_numin']=lay(numdef="(\\ x _ [#unIData (case [#unConstrData x] (\\ _ #headList))])").replace('(case d num)','(case d num)')
V['S_sndnum']=lay(op=SND,numdef="(\\ x _ [#unIData (case [#unConstrData x] (\\ _ #headList))])")
V['S_loopnum']=lay(search=SEARCH.replace(f"[op {HIT}]",inl),numdef="(\\ x _ [#unIData (case [#unConstrData x] (\\ _ #headList))])")
# V-B on top of R0
VS="(\\ key [(\\ p [p p]) (\\ s k l (case l [op (\\ a b [s s (case [#equalsData a key] k (case b k))])] k))])"
V['S_vb']=lay(search=VS,S3="unit").replace('(\\ addr ir _ _ ','(\\ addr ir _ ')
# explicit self-passing
def ex():
    s=lay(search=f"(\\ s key k l (case l [op (\\ a b (case [#equalsData a key] [s s key k] (case b k)))] k))")
    return s.replace('[search ','[search search ')
V['S_self']=ex()
V['S_sa']=lay().replace('[search addr (\\ v d','[(\\ sa [sa (\\ v d').replace('[search addr unit]','[sa unit]').replace(OUTS+']',OUTS+']) [search addr]]')
if __name__=='__main__':
    for n,s in V.items(): price(n,s)
