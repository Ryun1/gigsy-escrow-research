"""t2.py: exchanges on d6b and two-a, each alone; prints bits and run against the start"""
from p import *
N="(\\ _ #headList)"; START="[#unIData (case [#unConstrData bnd] "+N+")]"; CRED="(case [#unConstrData w] "+N+")"
SIG="(case g [W [#equalsData cre]])"; R="(case [(case tag #tailList (\\ _ dl)) [#unMapData "+SIG+"]] (\\ d _ [#unIData d]) cre)"
WL="(\\ s h t (case [test h] (case t [s s]) #headList))"
D=lambda n,*x: base(d6b,'d6b',n,*x)
T=lambda n,*x: base(twoa,'two-a',n,*x)
def base(b,bn,n,*x):
    r=f.price(b,C); s=sub(b,*x); q=f.price(s,C); each=[f.price(s,[c]) for c in C]; e0=[f.price(b,[c]) for c in C]
    if q is None: print(f'{bn:6}{n:58} refused'); return
    print(f'{bn:6}{n:58}{q[0]-r[0]:+4d} bits  {each[0][1]-e0[0][1]:+7.1f} /{each[1][1]-e0[1][1]:+7.1f}  avg {q[1]-r[1]:+6.1f}  price {q[2]:.2f}{"  <<< WIN" if q[2]<10173.005 else ""}')
    open(n.split(':')[0].strip()+'.src','w').write(s+'\n') if ':' in n else None
if __name__=='__main__':
    D('UNSAFE-refund-unsigned: map only under tag 0',(R,"(case (case tag [#tailList [#unMapData "+SIG+"]] dl) (\\ d _ [#unIData d]) cre)"))
    D('map opened under tag 0',(R,"(case [(case tag (\\ m [#tailList [#unMapData m]]) (\\ _ dl)) "+SIG+"] (\\ d _ [#unIData d]) cre)"))
    D('each tag ends by itself',(R,"[(case tag (\\ m (case [#tailList [#unMapData m]] error cre)) (\\ _ [#unIData [#headList dl]])) "+SIG+"]"))
    D('map opened by case, tag picks what takes it',(R,"(case (case [#unMapData "+SIG+"] (case tag (\\ _ t t) (\\ _ _ dl))) (\\ d _ [#unIData d]) cre)"))
    D('the same, each tag to its end',(R,"(case [#unMapData "+SIG+"] (case tag (\\ _ t (case t error cre)) (\\ _ _ [#unIData [#headList dl]])))"))
    D('pick by chooseList between key and deadline',(R,"[#chooseList [(case tag #tailList (\\ _ dl)) [#unMapData "+SIG+"]] cre [#unIData [#headList dl]]]"))
    D('deadline named as number at head of list case',(R,"(case [(case tag #tailList (\\ _ dl)) [#unMapData "+SIG+"]] (\\ d _ d) cre)"),("[#lessThanEqualsInteger "+START+"]","(\\ d [#lessThanEqualsInteger "+START+" [#unIData d]])"))
    D('start through O, comparison inside',("[#lessThanEqualsInteger "+START+"]","[O (\\ s _ [#lessThanEqualsInteger [#unIData s]]) bnd]"))
    D('winner address through O, key inside',("(case [#unConstrData "+CRED+"] (\\ kt","[O (\\ c _ (case [#unConstrData c] (\\ kt"),("(case tx "+N+")]))])","(case tx "+N+")]))) w]])") ) if 0 else None
    D('info opened after the redeemer is left whole',("(case more [O","(case more [O"))
    D('loop: self asked for only on a miss',(WL,"(\\ s h t (case [test h] (\\ _ (case t [s s])) (\\ _ #headList) s))"))
    D('knot at the let, list wrapped again',("(\\ test raw (case [#unListData raw] [(\\ p [p p]) "+WL+"]))","[(\\ p [p p]) (\\ s test raw (case [#unListData raw] (\\ h t (case [test h] [s s test (#L t)] #headList))))]".replace("(#L t)","[#listData t]")))
    D('key and list both picked by fields: LS before',("[#lessThanEqualsInteger "+START+"]","(\\ d [#lessThanInteger d "+START+"])")) if 0 else None
    D('output fields by case instead of N',("[O "+N+" [W","[O (\\ _ r (case r (\\ v _ v))) [W"))
    D('outputs by headList tailList',("(case tx "+N+")","[#headList [#tailList tx]]"))
    D('sixth field: two drops',("[#dropList 6 tx]","[#tailList [#dropList 5 tx]]"))
    D('hit gives a constant list pair: res twice',("(constr 1 res)","(constr 1 res)"))
    D('own test turned',("[#equalsData r own]","[#equalsData own r]"))
    D('payment turned (cost of equalsData)',("[W [#equalsData [#constrData kt [#mkCons","[W [#equalsData [#constrData kt [#mkCons"))
    T('one redeemer picked first and bound',("(\\ m [(case tag","(\\ m [(case tag"),("[O (case [#unMapData m] (\\ _ #chooseList)) w]","[O m w]"),("]) (case g [W [#equalsData cre]])]","]) (case [#unMapData (case g [W [#equalsData cre]])] (\\ _ #chooseList))]"))
    T('deadline by case',("[#unIData [#headList dl]]","(case dl (\\ d _ [#unIData d]))"))
    T('map passed to both sides',("(\\ m [(case tag","(\\ m [(case tag"))
