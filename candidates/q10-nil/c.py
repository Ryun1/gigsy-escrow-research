from a import *
U=lambda l:f"[#unListData [#headList {l}]]"
def P(lets,body): return prog(base+lets,body,None)
R=[]
import itertools
for nilv,sigret,payo,outer,rawf,hl in itertools.product(("false","u"),("h","creator"),("nest","one"),("let","inline"),(0,1),(0,1)):
    # p gets (miss, h) and returns a function of the tail
    if nilv=="u":
        F="[(\\ s [s s]) (\\ s u p l (case l [p [s s u p]] u))]"; f0_=lambda p:f"[find false {p}]"; ff=lambda p:f"[find unit {p}]"; end=lambda e:e
    else:
        F="[(\\ s [s s]) (\\ s p l (case l [p [s s p]] false))]"; f0_=ff=lambda p:f"[find {p}]"; end=lambda e:f"(case {e} unit)"
    lst=(lambda p,l:f"[{f0_(p)} {U(l)}]") if not rawf else (lambda p,l:f"(case {l} [fr {p}])")
    if rawf and nilv=="u": continue
    fr=" fr (\\ p raw _ [find p [#unListData raw]])" if rawf else ""
    pay="(\\ m o (case (case [#equalsData w [f0 o]] false [funded "+LOV('o')+"]) m (\\ _ w)))" if payo=="nest" else "(\\ m o (case (case [funded "+LOV('o')+"] datum [f0 o]) m))"
    if payo=="one": pay="(\\ m o (case [#equalsData w (case [funded "+LOV('o')+"] datum [f0 o])] m (\\ _ w)))"
    paycall=f"[{f0_(pay)} [#unListData o]]" if not rawf else f"[fr {pay} o e]"
    AWF=f"(\\ w e o _ (case e error {paycall}))"
    Wx=f"(case (case tag {OUTS} {EARLY}) (case fields {AWF} purpose))"
    sig=lst("(\\ m h (case [#equalsData [f0 datum] h] m (\\ _ h)))" if sigret=="h" else "(\\ m h (case [#equalsData [f0 datum] h] m (\\ _ [f0 datum])))","signers")
    fin=end("["+ff("(\\ m x (case [#equalsData [f0 [f0 [f1 i]]] [f0 [f0 [f1 x]]]] m))")+" t]")
    core_=f"(case [#equalsData [f0 [f0 {Wx}]] {sig}] {fin})"
    core_=f"(let (funded [#lessThanEqualsInteger {LOV('[f1 i]')}]) {core_})"
    if hl: core_=core_.replace("[f1 i]","own"); core_=f"(let (own [f1 i]) {core_})"
    body=lst(f"(\\ m i (case [#equalsData [f0 purpose] [f0 i]] m (\\ t {core_})))","ins")
    if outer=="inline": continue
    n=f"v6-{nilv}-{sigret}-{payo}-{rawf}{hl}"
    r=m(n,P(f"find {F}{fr} ada {ADA}",body),verbose=False)
    if r: R.append((r[0],r[1],round(r[2]),r[3],n))
    else: print("bad",n)
for x in sorted(R)[:8]: print(x)
