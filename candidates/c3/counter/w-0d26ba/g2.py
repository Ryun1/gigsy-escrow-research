from g import *
def lay(info,num,hl,dl,share,save=None):
    H='h' if hl else '#headList'; DR='dr' if dl else '#dropList'
    OP=lambda x:f"(case [#unConstrData {x}] {DR})"
    search=f"(\\ key k [(\\ p [p p]) (\\ s l (case l (\\ x (case {OP('x')} (\\ a b (case [#equalsData a key] [s s] (case b k))))) k))])"
    nx=lambda e: f"[#unIData (case [#unConstrData {e}] (\\ _ {H}))]"
    n=lambda l: f"[num {l}]" if num else nx(f"[{H} {l}]")
    I=f"[#unConstrData (case more (\\ _ {H}))]"
    if info==0: iw=lambda b:f"(case [#sndPair {I}] (\\ own opt {b}))"; own='own'; nn=n('opt')
    if info==1: iw=lambda b:f"(case {I} (\\ _ f {b}))"; own=f'[{H} f]'; nn=nx(f"(case f (\\ _ {H}))")
    if info==2: iw=lambda b:f"(case {I} (\\ _ f {b}))"; own=f'[{H} f]'; nn=n("[#tailList f]")
    S3="[sa unit]" if share else "[search addr unit]"; S2="sa" if share else "search addr"
    K2=f"(\\ v d (case [#equalsData v [{H} ir]] error (case [#subtractInteger {n('d')} {nn}] error {S3})))"
    s2=f"[{S2} {K2} [#unListData (case tr (\\ _ {H}))]]"
    if share: s2=let(s2,"sa","[search addr]")
    K1=f"(\\ out _ _ (case {OP('out')} (\\ addr ir {s2})))"
    b=f"(case {OP('tx')} (\\ ins tr (case [#tailList [#unMapData [{H} [{DR} 8 tr]]]] error [search {own} {K1} [#unListData ins]])))"
    b=f"(case {OP('c')} (\\ tx more {iw(b)}))"
    b=let(b,"search",search,*(("num",f"(\\ l {nx(f'[{H} l]')})") if num else ()))
    ls=(("h","#headList") if hl else ())+(("dr","#dropList") if dl else ())
    return f"(\\ c {let(b,*ls) if ls else b})"
if __name__=='__main__':
  for a in itertools.product((0,1,2),(0,1),(0,1),(0,1),(0,1)):
    price("M%d%d%d%d%d"%a,lay(*a),wrong=False)
