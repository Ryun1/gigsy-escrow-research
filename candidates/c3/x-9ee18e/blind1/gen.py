import sys
S='[#unListData [#headList (case [#unConstrData tx] (\\ z [#dropList 8]))]]'
K='[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ z #headList))] #dropList)]] (\\ z #headList))]'
CTX='(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r %s)))'
EQ='[#equalsByteString [#unBData k] [#unBData h]]'; EQD='[#equalsData k h]'
def out(n,body,ctx=CTX):
    for suf,e in (('',EQ),('d',EQD)):
        open(n+suf+'.src','w').write(ctx%body.replace('EQ',e).replace('$S',S).replace('$K',K)+'\n')
