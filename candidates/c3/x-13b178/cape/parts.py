"""parts.py: bits of the public contracts' parts against ours, free names bound outside and not counted"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/'lab')]
import uplc
def b(s,free): 
    w=lambda x:uplc.bits(uplc.parse('(\\ '+' '.join(free)+' '+x+')'))
    return w(s)-w('error')+4
F=['L','k','t','T','ref']
rows=[
('signed by k (from list L)','CAPE Scalus/Plinth: bool loop, then case','(case [(\\ g [g g]) (\\ g l (case l (\\ h r (case [#equalsData h k] [g g r] true)) false)) L] error unit)','[(\\ g (case L [g g])) (\\ g x n (case [#equalsData x k] (case n [g g]) unit))]'),
('own input by reference','CAPE Scalus: loop returns resolved output','[(\\ g [g g]) (\\ g l (case l (\\ h r (case [#equalsData [#headList [#sndPair [#unConstrData h]]] ref] [g g r] h)) error)) L]','[(\\ g (case L [g g])) (\\ g x n (case [#equalsData (case [#unConstrData x] (\\ _ #headList)) ref] (case n [g g]) x))]'),
('lower bound from interval T, finite','CAPE htlc: tag tested','[(\\ m (case [#fstPair m] error [#unIData [#headList [#sndPair m]]] error)) [#unConstrData [#headList [#sndPair [#unConstrData [#headList [#sndPair [#unConstrData T]]]]]]]]','[#unIData (case [#unConstrData (case [#unConstrData (case [#unConstrData T] (\\ _ #headList))] (\\ _ #headList))] (\\ _ #headList))]'),
('at least 2 of the keys (count, h given)','Splash/Aiken/Tezos: fold','(case [#lessThanInteger 1 [(\\ g [g g]) (\\ g l (case l (\\ x n (case [k x] [g g n] [#addInteger 1 [g g n]])) 0)) L]] error unit)','(case L k)'),
]
for n,src,a,o in rows: print(f'{n:42} {src:44} {b(a,F):4} ours {b(o,F):4}')
