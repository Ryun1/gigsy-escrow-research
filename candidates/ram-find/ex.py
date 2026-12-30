import sys; sys.path[:0]=['candidates/ram-find','candidates/auto','lab']
import hs; from core import *
L="(case [#unConstrData [fst w]] #dropList)"
V={"cons":hs.E_,
"ld":"[#equalsData creator (case [#unConstrData [fst w]] (\\ t (case t #headList #listData)))]",
"drop-bool":f"(case {L} (\\ h _ [#equalsData h creator]) false)",
"drop-red":f"[#equalsData creator (case {L} (\\ h _ h) red)]",
"ld-swap":"(case [#unConstrData [fst w]] (\\ t l (case t [#equalsData creator [#headList l]] false)))",
"ld-lam":"(case [#unConstrData [fst w]] (\\ t l (case l (\\ h _ (case t [#equalsData creator h] false)))))",
"ld-tag":"[#equalsData creator (case [#unConstrData [fst w]] (\\ t (case t #headList #constrData)))]"}
S=suite(400,8)
for n,e in V.items():
    hs.OPT_=0; b0=hs.BASE.replace(hs.E_,e); D=dict(hs.D0); b=b0
    for g in (("u",),("lov",),("walk",),("search",),("fst",))[::-1]: b=f"[(\\ {g[0]} {b}) {D[g[0]]}]"
    try:
        t=named(uplc.parse(b)); f=comp(t); rt=runtime(f); n_=bitsof(t); print(n,n_,rt and round(rt,1),'smooth',rt and round(5.5*n_+rt,1),'diffs',sum(allowed(f,c)!=w for c,w in S))
    except Exception as x: print(n,repr(x)[:80])
