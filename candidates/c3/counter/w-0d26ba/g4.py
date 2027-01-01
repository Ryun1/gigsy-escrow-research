from g import *
def lay(snd=1,inl_loop=0,H='#headList'):
    IN=lambda x:f"[#sndPair [#unConstrData {x}]]" if snd else f"(case [#unConstrData {x}] #dropList)"
    hit="(\\ a b (case [#equalsData a key] [s s] (case b k)))"
    search=f"(\\ key k [(\\ p [p p]) (\\ s l (case l {f'(\\ x (case (case [#unConstrData x] #dropList) {hit}))' if inl_loop else f'[op {hit}]'} k))])"
    nx=lambda e: f"[#unIData (case [#unConstrData {e}] (\\ _ {H}))]"
    if snd: K2=f"(\\ v d (case [#equalsData v [{H} ir]] error (case d [op (\\ m _ _ (case [#subtractInteger [#unIData m] [#unIData n]] error [search addr unit]))])))"
    else: K2=f"(\\ v d (case [#equalsData v [{H} ir]] error (case [#subtractInteger {nx(f'[{H} d]')} {nx(f'(case f (\\ _ {H}))')}] error [search addr unit])))"
    K1=f"[op (\\ addr ir _ _ [search addr {K2} [#unListData (case tr (\\ _ {H}))]])]"
    B=f"(case [#tailList [#unMapData [{H} [#dropList 8 tr]]]] error [search {'own' if snd else f'[{H} f]'} {K1} [#unListData ins]])"
    I=f"(case more (\\ _ {H}))"
    if snd: B=f"[op (\\ own opt (case opt [op (\\ n _ _ {B})])) {I}]"
    else: B=f"(case [#unConstrData {I}] (\\ _ f {B}))"
    b=f"[op [op (\\ ins tr more {B})]]"
    b=let(let(b,"search",search),"op",f"(\\ k x (case {IN('x')} k))")
    return b if H[0]=='#' else let(b,H,'#headList')
if __name__=='__main__':
  for a in itertools.product((0,1),(0,1),('#headList','h')): price("N%d%d%s"%(a[0],a[1],a[2][0].strip('#')),lay(*a))
