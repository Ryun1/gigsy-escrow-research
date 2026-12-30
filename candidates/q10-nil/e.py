from a import *
import itertools
R=[]
def P(lets,body): return prog(base+lets,body,None)
for lp,left,share,credlet,own1,lazy in itertools.product(("l","ht"),("top","g"),(0,1),(0,1),(0,1),(0,1)):
    ent="[(\\ s [s s [#unListData raw]]) (\\ s l (case l (\\ h (case [#equalsData [k h] v] [s s] [g h])) false))]" if lp=="l" else "[(\\ w (case [#unListData raw] [w w] false)) (\\ s h t (case [#equalsData [k h] v] (case t [s s] false) [g h t]))]"
    F=f"(\\ k v g raw _ {ent})"
    G="ret" if share else "(\\ h _ h)"
    kk="(\\ o (case [funded "+LOV('o')+"] red [f0 o]))"
    pay=f"[find {kk} w {G if left=='top' else f'(case e error {G})'}]"
    if left=="top": pay=f"(case e error {pay})"
    Wx=f"[f0 (case (case tag {OUTS} {EARLY}) (case fields (\\ w e {pay}) range))]"
    cv="own" if own1 else "[f1 i]"
    C="cred" if credlet else CR; v="[cred i]" if credlet else f"[f0 [f0 {cv}]]"
    fin=f"[find {C} {v} nil [#listData t] nil]"
    if lazy: fin=f"(case t (\\ _ _ {fin}) false)"
    core_=f"(let (funded [#lessThanEqualsInteger {LOV(cv)}]) (case [#equalsData [f0 [f0 {Wx}]] (case signers [find (\\ x x) [f0 datum] {G}])] (case {fin} unit)))"
    if own1: core_=f"(let (own [f1 i]) {core_})"
    body=f"(case ins [find f0 [f0 purpose] (\\ i t {core_})])"
    n=f"v9-{lp}-{left}-{share}{credlet}{own1}{lazy}"
    r=m(n,P((f"cred {CR} " if credlet else "")+("ret (\\ h _ h) " if share else "")+f"find {F} ada {ADA}",body),verbose=False)
    if r: R.append((r[0],r[1],round(r[2]),r[3],n))
    else: print("bad",n)
for x in sorted(R)[:6]: print(x)
print("smallest",min(R,key=lambda r:r[1]))
