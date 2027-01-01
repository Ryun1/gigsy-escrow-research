from g import *
H='h'
OP=lambda x:f"(case [#unConstrData {x}] #dropList)"
nx=lambda e: f"[#unIData (case [#unConstrData {e}] (\\ _ {H}))]"
def vb(num,h=1):
    search=f"(\\ key [(\\ p [p p]) (\\ s k l (case l (\\ x (case {OP('x')} (\\ a b [s s (case [#equalsData a key] k (case b k))]))) k))])"
    n=lambda l: f"[num {l}]" if num else nx(f"[h {l}]")
    if num: I=lambda b:f"(case [#sndPair [#unConstrData (case more (\\ _ h))]] (\\ own opt {b}))"; own='own'; nn=n('opt')
    else: I=lambda b:f"(case [#unConstrData (case more (\\ _ h))] (\\ _ f {b}))"; own='[h f]'; nn=nx("(case f (\\ _ h))")
    K2=f"(\\ v d (case [#equalsData v [h ir]] error (case [#subtractInteger {n('d')} {nn}] error unit)))"
    K1=f"(\\ out _ (case {OP('out')} (\\ addr ir [search addr {K2} [#unListData (case tr (\\ _ h))]])))"
    b=f"(case {OP('tx')} (\\ ins tr (case [#tailList [#unMapData [h [#dropList 8 tr]]]] error [search {own} {K1} [#unListData ins]])))"
    b=f"(case {OP('c')} (\\ tx more {I(b)}))"
    b=let(b,"search",search,*(("num",f"(\\ l {nx('[h l]')})") if num else ()))
    r=f"(\\ c {let(b,'h','#headList')})"
    return r if h else f"(\\ c {b})".replace('[h ','[#headList ').replace(' h)',' #headList)')
for a in (0,1):
  for h in (0,1): price(f"V{a}{h}",vb(a,h))
