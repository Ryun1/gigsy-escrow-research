from a import *
import itertools
R=[]
def P(lets,body): return prog(base+lets,body,None)
for ell,own1,lazy,cl,ex,order in itertools.product((0,1),(0,1),(0,1),(0,1),(0,1),("kvc","vkc","ckv")):
    if order=="ckv": continue
    L=f"(\\ {' '.join(order)} raw _ "+("[(\\ s [s s [#unListData raw]]) (\\ s l (case l (\\ h (case [#equalsData [k h] v] [s s] (\\ _ (case c l v)))) unit))])" if not ell else "[(\\ w (case [#unListData raw] [w w] unit)) (\\ s h t (case [#equalsData [k h] v] (case t [s s] unit) (case c [#mkCons h t] v)))])")
    call=lambda k,v,c:"[find "+" ".join(dict(k=k,v=v,c=c)[x] for x in order)+"]"
    cv="own" if own1 else "[f1 i]"
    C="cred" if cl else CR; v=f"[f0 [f0 {cv}]]"
    fin=call(C,v,"true")[:-1]+" [#listData t] nil]"
    if lazy: fin=f"(case t (\\ _ _ {fin}) unit)"
    pay=f"(case fields [find {K}] purpose)" if order=="kvc" else f"(case fields (\\ w [find w {K}]) purpose)"
    W=f"(case (case tag {OUTS} {EARLY}) {pay})"
    A=f"[f0 [f0 {W}]]" if not ex else f"(case [#unConstrData [f0 {W}]] (\\ q (case q #headList #listData)))"
    b=f"(let (funded [#lessThanEqualsInteger {LOV(cv)}]) (case [#equalsData {A} (case signers {call('(\\ x x)','[f0 datum]','true')})] {fin}))"
    if own1: b=f"(let (own [f1 i]) {b})"
    body=f"(case (case ins {call('f0','[f0 purpose]','false')}) (\\ i t {b}))"
    for pos in (0,1,2):
        z=["cred "+CR+" "] if cl else []
        lets=z+[f"find {L} "]; lets.insert(min(pos,len(lets)),f"ada {ADA} ")
        n=f"v2x-{ell}{own1}{lazy}{cl}-{order}{pos}"+("-exact" if ex else "")
        r=m(n,P("".join(lets),body),verbose=False)
        if r: R.append((ex,r[0],r[1],round(r[2]),r[3],n))
        else: print("bad",n)
for ex in (0,1):
    for x in sorted(r for r in R if r[0]==ex)[:3]: print(x)
print("smallest",min((r for r in R if not r[0]),key=lambda r:(r[2],r[3])))
# exact price of the cmp basin
s=Path("candidates/q10-nil/v7-top-0ckv0.src").read_text(); i=s.index("[f0 [f0 [f0 (case (case tag")
d=0
for j in range(i,len(s)):
    d+=(s[j] in "([")-(s[j] in ")]")
    if d==0: break
e=s[i:j+1]; inner=e[len("[f0 "):-1]
m("v7-exact",s.replace(e,f"(case [#unConstrData {inner}] (\\ q (case q #headList #listData)))"))
