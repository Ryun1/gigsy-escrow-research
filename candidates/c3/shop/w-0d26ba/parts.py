import sys; sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/lab')
import uplc
env='c e f outs rest sel pr s l a v HOLE'.split()
b=lambda s: uplc.bits(uplc.conv(uplc.read(uplc.tokens(s)),env),0)
H=12
P={'opener and binding':b('(\\ h _ (case [#unConstrData h] #dropList))')+8,
'context':b('(case [#unConstrData c] (\\ _ f HOLE))')-H,
'transaction':b('(case (case (case f e) (\\ _ #tailList)) (\\ outs rest HOLE))')-H,
'datum':b('(case (case (case (case (case f (\\ _ #tailList)) e) e) e) (\\ sel pr HOLE))')-H,
'loop start':b('[(\\ s [s s [#unListData outs]]) HOLE]')-H,
'loop':b('(\\ s l (case HOLE (\\ _ [s s]) unit))')-H,
'open output':b('(case (case l e) (\\ a v HOLE))')-H,
'address':b('(case [#equalsData a sel] l HOLE)')-H,
'enough':b('(case [#lessThanInteger HOLE HOLE] HOLE l)')-3*H,
'price':b('[#unIData [#headList pr]]'),'redeemers':b('[#tailList [#unMapData [#headList [#dropList 6 rest]]]]')}
P['version and c']=28; t=uplc.bits(uplc.parse(open('c2.src').read())); P['amount (rest)']=t-sum(P.values()); print(P,t)
