"""Run-time-first variants of 217: each change alone, then every compatible combination. Exact bits and steps; quick 500-case diff check on the good ones."""
import sys, itertools; sys.path.insert(0,'candidates/auto')
from core import *
BASE=open('candidates/gigsy-217.src').read()
F0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"
F1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
LOOP_IN="[(\\ w (case [#unListData raw] [w w])) (\\ s h t "
def rep(s,a,b,n=1):
    assert s.count(a)>=1,(a,s.count(a)); return s.replace(a,b)
def hd(s): return rep(rep(s,"(let (f0 ","(let (hd #headList f0 "),"(\\ _ #headList)","(\\ _ hd)").replace("[#headList (case","[hd (case")
def hdtl(s): return rep(hd(s),"(let (hd #headList","(let (tl #tailList hd #headList").replace("#tailList)","tl)")
def f1case(s): return rep(s,F1,"(\\ x (case [#unConstrData x] (\\ _ l (case l (\\ _ #headList)))))")
def f1drop(s): return rep(s,F1,"(\\ x (case (case [#unConstrData x] (\\ _ #tailList)) (\\ h _ h)))")
def f0case(s): return rep(s,F0,"(\\ x (case [#unConstrData x] (\\ _ l (case l (\\ h _ h)))))")
def nodatum(s): return s.replace("datum [f0 [f1 purpose]] funded","funded").replace("[f1 datum]","[f1 [f0 [f1 purpose]]]").replace("[f0 datum]","[f0 [f0 [f1 purpose]]]").replace("] datum [f0 o]","] red [f0 o]")
def ff(s): return rep(s,"find (\\ k","ff (\\ x (case [#unConstrData (case [#unConstrData x] (\\ _ #headList))] (\\ _ #headList))) find (\\ k").replace("[f0 [f0 [f1 h]]]","[ff [f1 h]]").replace("[f0 [f0 z]]","[ff z]").replace("[f0 [f0 (case","[ff (case").replace("purpose))]]","purpose))]")
def ff2(s): return rep(ff(s),"(\\ x (case [#unConstrData (case [#unConstrData x] (\\ _ #headList))] (\\ _ #headList)))","(\\ x [f0 [f0 x]])")
def lov(s): return s.replace("ada [#lookupCoin $ $])","ada (\\ o [#lookupCoin $ $ [#unValueData [f1 o]]]))").replace("[ada [#unValueData [f1 o]]]","[ada o]").replace("[ada [#unValueData [f1 (case ins [find f0 [f0 purpose] false])]]]","[ada (case ins [find f0 [f0 purpose] false])]")
def ctx1(s): return s.replace("(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more ","(case (case [#unConstrData ctx] (\\ _ #tailList)) (\\ red more ").replace("[#unConstrData tx]","[#unConstrData [f0 ctx]]")[:-1].rstrip()[:-1] if False else None
def openp(s):   # open the purpose once: ref and [Some datum]
    s=s.replace("(case [#unConstrData red]","(case [#unConstrData purpose] (\\ _ pl (case pl (\\ ref sd (case [#unConstrData red]").replace("[f0 purpose]","ref").replace("[f1 purpose]","[#headList sd]").replace("[f0 o]))] purpose)","[f0 o]))] range)")
    return s.rstrip()+"))))"
def yout(s):    # knot tied outside: no second closure on entry, recursion pays instead
    a=s.index("find (\\ k"); b=s.index(" ada [#look"); old=s[a:b]
    M=old[old.index("(case [#equalsData [k h] v]"):].rstrip(); M=M[:-3]   # drop )])
    M=M.replace("(case t [s s])","[s s k v c [#listData t] t]")
    return s[:a]+"find [(\\ s [s s]) (\\ s k v c raw _ (case [#unListData raw] (\\ h t "+M+")))]"+s[b:]
def miss(s): return rep(s,"(case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)","(case (case c [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] false) z)")
def drop8(s):   # signers straight from the field list, range fetched only by a refund
    s=s.replace("(case [#dropList 7 ins] (\\ range signers\n","").replace("[f0 [f0 [f0 range]]]","[f0 [f0 [f0 [#headList [#dropList 7 ins]]]]]").replace("(case signers [find","(case [#dropList 8 ins] [find").rstrip()
    return s[:-2]
def f0in(s): return s.replace("(\\ o (case [funded","(\\ o (case [funded").replace("datum [f0 o])","datum (case [#unConstrData o] (\\ _ #headList)))")
def refk(s):    # inputs: k inlined closure-free is the same f0; range fallback only
    return s.replace("[f0 o]))] purpose)","[f0 o]))] range)")
VS=dict(hd=hd,hdtl=hdtl,f1case=f1case,f1drop=f1drop,f0case=f0case,nodatum=nodatum,ff=ff,ff2=ff2,lov=lov,openp=openp,yout=yout,miss=miss,drop8=drop8,f0in=f0in,range=refk)
def meas(s):
    t=named(uplc.parse(s)); f=comp(t); r=runtime(f)
    if r is None: return None
    b=bitsof(t); return award(b,r),b,r,5.5*b+r,f
if __name__=="__main__":
    S=suite(500,3); a0,b0,r0,s0,_=meas(BASE); print(f"base award {a0:.1f} bits {b0} run {r0:.1f} smooth {s0:.1f}")
    for n,g in VS.items():
        try: m=meas(g(BASE))
        except (SyntaxError,NameError,AssertionError,IndexError) as e: print(n,"BUILD",repr(e)[:90]); continue
        if m is None: print(n,"FAILS an award"); continue
        print(f"{n:8} award {m[0]:.1f}  bits {m[1]-b0:+4}  run {m[2]-r0:+7.1f}  smooth {m[3]-s0:+7.1f}  diffs {sum(allowed(m[4],c)!=w for c,w in S)}")
