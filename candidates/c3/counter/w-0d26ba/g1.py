from g import *
OP=lambda x:f"(case [#unConstrData {x}] #dropList)"
def lay(op,num,loopop):
    # op: 0 inline, 1 open helper, 2 continuation helper ; loopop same for the loop
    def o(k,x,m): return [f"(case {OP(x)} {k})", f"(case [open {x}] {k})", f"[op {k} {x}]"][m]
    hit="(\\ a b (case [#equalsData a key] [s s] (case b k)))"
    cons=f"[op {hit}]" if loopop==2 else f"(\\ x {o(hit,'x',loopop)})"
    search=f"(\\ key k [(\\ p [p p]) (\\ s l (case l {cons} k))])"
    n=lambda l: f"[num {l}]" if num else f"[#unIData (case [#unConstrData [h {l}]] (\\ _ h))]"
    K2=f"(\\ v d (case [#equalsData v [h ir]] error (case [#subtractInteger {n('d')} {n('opt')}] error [search addr unit])))"
    K1=f"(\\ out _ _ {o(f'(\\ addr ir [search addr {K2} [#unListData (case tr (\\ _ h))]])','out',op)})"
    body=f"(\\ ins tr (case [#tailList [#unMapData [h [#dropList 8 tr]]]] error [search own {K1} [#unListData ins]]))"
    b=o(f"(\\ tx more (case [#sndPair [#unConstrData (case more (\\ _ h))]] (\\ own opt {o(body,'tx',op)})))",'c',op)
    b=let(b,"search",search,*(("num",f"(\\ l [#unIData (case [#unConstrData [h l]] (\\ _ h))])") if num else ()))
    if 2 in(op,loopop): b=let(b,"op",f"(\\ k x (case {OP('x')} k))")
    if 1 in(op,loopop): b=let(b,"open",f"(\\ x {OP('x')})")
    return f"(\\ c {let(b,'h','#headList')})"
for a in itertools.product((0,1,2),(0,1),(0,1,2)):
    if {a[0],a[2]}=={1,2}: continue
    price("L%d%d%d"%a,lay(*a))
