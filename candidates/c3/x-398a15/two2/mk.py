#!/usr/bin/env python3
"""mk.py: exact versions of quant-1-tom's idea (signers outside, a hit returns the signers' rest). Writes NAME.src for each."""
from pathlib import Path
D=Path(__file__).parent
SOME='[#headList (case [#unConstrData (case rest (\\ _ #headList))] #dropList)]'
KD='(case [#unConstrData %s] (\\ _ #headList))'%SOME
KEYS='[#unListData %s]'%KD
SIGS='[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]'
wrap=lambda b:'(\\ c (case [#unConstrData c] (\\ _ f (case f (\\ tx rest %s)))))'%b
EQB='[#equalsByteString [#unBData s] [#unBData k]]'; EQB1='[#equalsByteString s [#unBData k]]'; EQD='[#equalsData s k]'
P={}
for n,eq in (('b',EQB),('d',EQD)):
    work='(\\ self k ks s (case %s [(case ks [self self] (\\ _ ss (case ss [start self]))) s] (\\ x x)))'%eq
    body='[(\\ find [(\\ _ unit) (case (case %s find) find)]) [start %s]]'%(SIGS,work)
    P['tom-'+n]=wrap('[(\\ start %s) (\\ w (case %s [w w]))]'%(body,KEYS))
    P['kl-'+n]=wrap('[(\\ K [(\\ start %s) (\\ w (case K [w w]))]) %s]'%(body,KEYS))      # the keys' list named outside
    # the loop closes over find itself: the end of the keys goes on with the outer search, which needs no start
    # outer: F = (\ g s ss ..) walks the signers; inner walks K
    inner='(\\ self k ks (case %s (case ks [self self] (case ss [g g])) ss))'%eq
    P['two-'+n]=wrap('[(\\ K [(\\ find [(\\ _ unit) (case [find %s] find2)]) x]) %s]'%(SIGS,KEYS)) if 0 else None
P={k:v for k,v in P.items() if v}
if __name__=='__main__':
    for k,v in P.items(): (D/(k+'.src')).write_text(v+'\n')
    print(*P)
