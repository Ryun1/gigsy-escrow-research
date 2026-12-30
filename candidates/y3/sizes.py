import sys; sys.path[:0]=["lab","candidates/y3"]
import uplc, gen
def b(s,env=()): 
    t=uplc.conv(uplc.read(uplc.tokens(s)),list(env)); return uplc.bits(t,24)-24
E=["x","rest","s","h","t"]
for n,v in dict(base=gen.SE,s1=gen.loop(f"[(\\ r (case [k h] r (\\ x x))) (case t [s s] {gen.FAIL})]"),s2=gen.STR,s3=gen.LAZ,s6=gen.FIL,s7=gen.FIL2,s11=gen.PAR,s12=gen.F,
 has=gen.has("r"),eq_base="[#equalsData x]",eq_lam="(\\ h r (case [#equalsData x h] r (\\ y y)))",eq_lazy="(\\ h r (case [#equalsData x h] !r (\\ y y)))",eq_ite="(\\ h [#ifThenElse [#equalsData x h] (\\ y y)])",eq_par="(\\ h t q (case [#equalsData x h] (case t q) (\\ y y)))",eq_own="(\\ s h t (case [#equalsData x h] (case t [s s]) (\\ y y)))").items(): print(n,b(v,E))
G=["ins4","txr5","rd18","own9","w22","tag20","first2","open1","search3","has"]
for n,v in dict(inp_base=gen.INP,inp_s2=gen.inp("rest"),inp_s3=gen.inp("!rest"),inp_s12=gen.i12).items(): print(n,b(v,G))
