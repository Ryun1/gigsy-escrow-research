import g
g.OK=g.OK[:60]
from g import *
H='h'
def conv(call,num,nev,pay=1):
    N=f"(\\ s x r2 (case [#equalsData (case [#unConstrData x] (\\ _ h)) addr] (case r2 [s s] unit)))"
    NEV=f"[(\\ g (case r [g g] unit)) {N}]"
    if num: sub="(case [#subtractInteger [#unIData (case [#unConstrData [h dr]] (\\ _ h))] [#unIData (case [#unConstrData (case info (\\ _ h))] (\\ _ h))]] error "+NEV+")"
    else: sub="(case [#equalsData [h dr] [#constrData 2 [#mkCons [#iData [#addInteger t [#unIData (case [#unConstrData (case info (\\ _ h))] (\\ _ h))]]] nil]]] error "+NEV+")"
    def lp(L,body): return f"[lc {L} {body}]" if call else f"[(\\ g (case {L} [g g])) {body}]"
    L2=lp("[#unListData (case rest (\\ _ h))]",f"(\\ s x r (case [open x] (\\ a b (case [#equalsData a addr] (case r [s s]) (case b (\\ v dr (case [#equalsData v [h irest]] error {sub})))))))")
    L1=lp("[#unListData ins]",f"(\\ s x r (case [open x] (\\ re o (case [#equalsData re [h info]] (case r [s s]) (case [open [h o]] (\\ addr irest {L2}))))))")
    b=f"(case [#unConstrData (case more (\\ _ h))] (\\ t info (case [open tx] (\\ ins rest (case [#tailList [#unMapData [h [#dropList 8 rest]]]] error {L1})))))"
    b=f"(case [open c] (\\ tx more {b}))"
    if call: b=let(b,'lc','(\\ l g (case l [g g]))')
    return f"(\\ c {let(b,'open','(\\ x (case [#unConstrData x] (\\ _ f f)))','h','#headList')})"
for c in (0,1):
    for n in (0,1): price(f"C{c}{n}",conv(c,n,0))
