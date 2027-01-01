"""t3.py: exchanges that need the datum opened inside the second value (e-left's d-datum-inside)"""
from p import *; import t2
di=open(R+'candidates/c3/x-c05188/e-left/d-datum-inside.src').read().strip()
N="(\\ _ #headList)"; SIG="(case g [W [#equalsData cre]])"; ST="[#unIData (case [#unConstrData bnd] "+N+")]"
OLD="(case opt [O [O (\\ cre dl nil _ (case [(case tag #tailList (\\ _ dl)) [#unMapData "+SIG+"]] (\\ d _ [#unIData d]) cre))]])"
D=lambda n,*x: t2.base(di,'inside',n,*x)
D('tag asked once, each tag to its end',(OLD,"(case opt [O [O (\\ cre dl nil _ [(case tag (\\ m (case [#tailList [#unMapData m]] error cre)) (\\ _ [#unIData [#headList dl]])) "+SIG+"])]])"))
D('datum list whole, its own rest as the list',(OLD,"(case opt [O (\\ d _ (case [#unConstrData d] (\\ _ l (case l (\\ cre dl (case [(case tag #tailList (\\ _ dl)) [#unMapData "+SIG+"]] (\\ d _ [#unIData d]) cre))))))])"))
D('redeemer opened inside too, tag there',("(\\ red (case [#unConstrData red] (\\ tag fs more","(\\ red more (case [#unConstrData red] (\\ tag fs"),)
D('key named by itself, datum rest left on the stack',(OLD,"[(case opt [O [O (\\ cre dl _ _ [(case tag (\\ m (case [#tailList [#unMapData m]] error (\\ _ cre))) (\\ _ (\\ x [#unIData [#headList x]]))) "+SIG+" dl])]])]"))if 0 else None
D('datum tail picked before the signature is asked',(OLD,"(case opt [O [O (\\ cre dl nil _ (case (case [#unMapData "+SIG+"] (case tag (\\ _ t t) (\\ _ _ dl))) (\\ d _ [#unIData d]) cre))]])"))
D('N named',("(let (W","(let (N "+N+" W")) if 0 else None
