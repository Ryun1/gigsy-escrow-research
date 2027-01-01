"""gen4.py: one branch for hit and miss (`case` on a list or on a unit) on shop and swap; a hit then gives a half-applied loop, so the end needs a wrapper"""
from gen import w,pay,OUTS,shopT,swapT
for N,T in (('shop',shopT),('swap',swapT)):
    amt=T().replace('(case [#equalsData a m] false ','',1)[:-1]
    U='(\\ _ unit)'
    # 8 the test picks the rest of the list or a unit; [(case PICKED s) s]
    w(f'{N}__one', pay(f'[{U} [(\\ s [(case {OUTS} s) s]) [o (\\ a v r s [(case (case [#equalsData a m] r (case {amt} r unit)) s] s])]]]').replace('unit)) s] s]','unit)) s) s]'))
    # 8b with the loop first: a hit is [p p]
    w(f'{N}__one-b', pay(f'[{U} [(\\ p (case {OUTS} [p p])) (\\ p [o (\\ a v r (case (case [#equalsData a m] r (case {amt} r unit)) [p p]))])]]'))
    # 8c two branches: a miss as in the best program, the test picks list or unit, no wrapper: the control for the pick alone
    w(f'{N}__pick', pay(f'[(\\ s [(case {OUTS} s) s]) [o (\\ a v r s (case (case [#equalsData a m] false {amt}) [(case r s) s] unit))]]'))
