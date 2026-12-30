"""Second round: squeezes of the best skeletons, and the 'vacuous check' loop."""
import sys; sys.path[:0]=['lab','candidates/r2-scratch']
from skel import *
def fixp(s):
    st=[];o=[]
    for c in s:
        if c in "([": st.append(c)
        if c in ")]":
            while st and st[-1]!={')':'(',']':'['}[c]: o.append({'(':')','[':']'}[st.pop()])
            if not st: continue
            st.pop()
        o.append(c)
    while st: o.append({'(':')','[':']'}[st.pop()])
    return "".join(o)
real=cost.load(uplc.ROOT/"data/intel/2026-12-27T1358-Ennyw-1193.hex")
def run(S,n=1500,write=True):
    for k,s in S.items():
        s=fixp(s)
        if write: (D/f"{k}.src").write_text(s+"\n")
        try: t=uplc.parse(s); r=cost.score(t)
        except Exception as e: print(k,"FAILS",type(e).__name__,e); continue
        R=random.Random(7); d=0
        for i in range(n):
            runs=fuzz.gen(R); d+= all(fuzz.ok(real,c) for c in runs)!=all(fuzz.ok(t,c) for c in runs)
        print(f"{k:18} {r['award']} {r['bytes']}B bits {r['bits']} steps {r['steps']:.0f} exec {r['award']-44*r['bytes']}  fuzz{n} diffs {d}")
T={}
# S7: no flag. A missed element can never equal the found one, so the same 'is another one like it' check may run on every
# list if the comparison key is the identity for signers and outputs, and the credential for inputs.
VAC="find (\\ k c v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case [#equalsData [c h] [c z]] z)) (case t [s s])] h))])"
T['s7-vacuous']=prog([F0,F1,ADA,VAC],
 "(let ("+DAT+" funded [#lessThanEqualsInteger "+LOV("[f1 (case ins [find f0 (\\ h [f0 [f0 [f1 h]]]) [f0 purpose]])]")+"]) "
 "(case [#equalsData [f0 [f0 [f0 (case (case tag (case ins (\\ _ #tailList)) "+TIME+") (case fields (\\ w n (case n error [find (\\ o (case [funded "+LOV("o")+"] datum [f0 o])) (\\ x x) w])) range))]]]"
 " (case signers [find (\\ x x) (\\ x x) [f0 datum]])] unit)")
# S1 squeezed: step functions take the lazy rest first; output step tests address then money so no marker; self-award uses w
A1="fold (\\ f raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t [f h (~ (case t [s s]))])])"
INP="(case ins [fold (\\ h r (case [#equalsData [f0 h] [f0 purpose]] [(\\ z (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z)) !r] [f1 h]))])"
T['s1b-foldr']=prog([F0,F1,ADA,A1],
 "(let ("+DAT+" funded [#lessThanEqualsInteger "+LOV(INP)+"]) "
 "(case [#equalsData [f0 [f0 (case (case tag (case ins (\\ _ #tailList)) "+TIME+") (case fields (\\ w n [fold (\\ o r (case [funded "+LOV("o")+"] !r (case [#equalsData [f0 o] w] !r (case n error w))))]) purpose))]]"
 " (case signers [fold (\\ x r (case [#equalsData x [f0 datum]] !r x))])] unit)")
# S1c: strict fold (no delay/force): the end of a list is unit, which every later use refuses
A2="fold (\\ f raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t [f h (case t [s s] unit)])])"
INP2=INP.replace("!r","r")
T['s1c-strict']=prog([F0,F1,ADA,A2],
 "(let ("+DAT+" funded [#lessThanEqualsInteger "+LOV("(case ins [fold (\\ h r (case [#equalsData [f0 h] [f0 purpose]] (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 r]]] r) [f1 h]))])")+"]) "
 "(case [#equalsData [f0 [f0 (case (case tag (case ins (\\ _ #tailList)) "+TIME+") (case fields (\\ w n [fold (\\ o r (case [funded "+LOV("o")+"] r (case [#equalsData [f0 o] w] r (case n error w))))]) purpose))]]"
 " (case signers [fold (\\ x r (case [#equalsData x [f0 datum]] r x))])] unit)")
if __name__=="__main__": run(T)
