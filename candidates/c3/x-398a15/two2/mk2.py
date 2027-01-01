#!/usr/bin/env python3
"""mk2.py: exact versions, the inner loop closes over the signer. g = outer search, w = walk over the keys."""
from pathlib import Path
import mk; D=Path(__file__).parent; P={}
OPT='(case [#unConstrData (case rest (\\ _ #headList))] #dropList)'
EQS={'b':'[#equalsByteString [#unBData s] [#unBData k]]','d':'[#equalsData s k]'}
MAIN='[(\\ G [(\\ _ unit) (case (case %s [G G]) [G G])]) %%s]'%mk.SIGS
MAIN2='[(\\ f [(\\ _ unit) (case (case %s f) f)]) [(\\ g [g g]) %%s]]'%mk.SIGS
MAIN3='[(\\ _ unit) [(\\ f (case (case %s f) f)) [(\\ g [g g]) %%s]]]'%mk.SIGS
for e,eq in EQS.items():
    G=lambda K:'(\\ g s ss [(\\ w (case %s [w w])) (\\ w k ks (case %s (case ks [w w] (case ss [g g])) ss))])'%(K,eq)
    for m,M in (('',MAIN),('f',MAIN2)):
        P['cl-in'+m+'-'+e]=mk.wrap(M%G(mk.KEYS))                                                         # keys reopened for every signer (control)
        P['cl-K'+m+'-'+e]=mk.wrap('[(\\ K %s) %s]'%(M%G('K'),mk.KEYS))                                   # the list named
        P['cl-some'+m+'-'+e]=mk.wrap('(case %s (\\ o _ %s))'%(OPT,M%G('[#unListData (case [#unConstrData o] (\\ _ #headList))]')))   # the option named by case
        P['cl-dl'+m+'-'+e]=mk.wrap('(case [#unConstrData %s] (\\ _ q %s))'%(mk.SOME,M%G('[#unListData [#headList q]]')))
if __name__=='__main__':
    for k,v in P.items(): (D/(k+'.src')).write_text(v+'\n')
    print(*P)
