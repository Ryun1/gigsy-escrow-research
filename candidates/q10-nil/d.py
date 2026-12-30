from a import *
import itertools
R=[]
ID="(\\ x x)"
def P(lets,body): return prog(base+lets,body,None)
for left,held,idl,order,cmpk in itertools.product(("top","k","cmp"),(0,1),(0,1),("ckv","kcv","kvc"),(0,1)):
    if cmpk and idl: continue
    # 224 basin: skipped items must differ from the hit under g; hit returns the item
    g="k" if False else "g"
    names={"ckv":"g k v","kcv":"k g v","kvc":"k v g"}[order]
    call=lambda k,v,gg:"[find "+" ".join({"g":gg,"k":k,"v":v}[x] for x in names.split())+"]"
    F=f"(\\ {names} raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case [#equalsData [g h] [g z]] z)) (case t [s s])] h))])"
    I="id" if idl else ID
    own=f"[f1 (case ins {call('f0','[f0 purpose]',CR)})]"
    kk="(\\ o (case [funded "+LOV('o')+"] red "+("(case e error [f0 o])" if left=="k" else "[f0 o]")+"))"
    gg="(case e error "+I+")" if left=="cmp" else I
    if cmpk: # signers reuse id for both through a helper, payouts reuse K for both
        F2=" two (\\ k [find k k])" if order!="kvc" else None
        if F2 is None or left=="cmp": continue
        c2=lambda k,v:f"[two {k} {v}]"
    else: F2=""; c2=None
    pay=(c2(kk,"w") if cmpk else call(kk,"w",gg))
    if left=="top": pay=f"(case e error {pay})"
    if cmpk: sig=c2(ID,"[f0 datum]")
    else: sig=call(I,"[f0 datum]",I)
    Wx=f"[f0 (case (case tag {OUTS} {EARLY}) (case fields (\\ w e {pay}) range))]"
    body=f"(let (funded [#lessThanEqualsInteger {LOV(own)}]) (case [#equalsData [f0 [f0 {Wx}]] (case signers {sig})] unit))"
    lets=(f"id {ID} " if idl else "")+f"find {F}{F2} ada {ADA}"
    n=f"v7-{left}-{idl}{order}{cmpk}"
    r=m(n,P(lets,body),verbose=False)
    if r: R.append((r[0],r[1],round(r[2]),r[3],n))
    else: print("bad",n)
for x in sorted(set(R))[:8]: print(x)
