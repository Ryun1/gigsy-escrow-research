"""Writes the walks of T2. Suffix d: #equalsData."""
from pathlib import Path
W=Path(__file__).parent
B='[#equalsByteString [#unBData x] [#unBData y]]'; D='[#equalsData x y]'
K='[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]'
CT=lambda t:'(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r %s)))'%t
S='[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]'
CELL=lambda t:'(case (case [#unConstrData tx] (\\ _ [#dropList 8])) (\\ s _ %s))'%t
WR='(\\ _ unit)'
L={}
P2=f'[{WR} [(case [(case {K} g) g] g) g]]'
# n1: g = the walk over the signers, begun once, waiting for a key; what follows the key stays on the stack
L['n1']=CT(f'[(\\ g {P2}) [(\\ h (case {S} [h h])) (\\ h y n x (case EQ [(case n [h h] (\\ _ m z [(case m z) unit])) x] (\\ m _ m)))]]')
# n2: the rest of the walk built beforehand
L['n2']=CT(f'[(\\ g {P2}) [(\\ h (case {S} [h h])) (\\ h y n [(\\ k x (case EQ [k x] (\\ m _ m))) (case n [h h] (\\ _ m z [(case m z) unit]))])]]')
# n3: no z; the end begins the walk again, S closed in a cell
L['n3']=CT(CELL(f'[(\\ h [(\\ g [{WR} (case (case {K} g) g)]) (case [#unListData s] [h h])]) (\\ h y n x (case EQ [(case n [h h] (\\ _ m (case m (case [#unListData s] [h h])))) x] (\\ m m)))]'))
if __name__=='__main__':
    for n,p in L.items():
        (W/f'{n}.src').write_text(p.replace('EQ',B)+'\n'); (W/f'{n}d.src').write_text(p.replace('EQ',D)+'\n')
