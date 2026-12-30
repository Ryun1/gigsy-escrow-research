import sys; sys.path.insert(0,'candidates/n2-cleanroom')
import mk
from mk import *
T=T1.replace('NIL','extra')
base=whole(SIG,chk(T,PAY))
v={}
# a: range opened by chain, first gone from refund, win opened by continuation
LEr="[open [open [open (\\ t1 a1 b1 c1 (case [#lessThanEqualsInteger [#unIData t1] [#unIData [#headList dl]]] false))]] range]"
# b: nested flow, `nil` in T and extra passed as a flowing argument
v['n1']=base.replace("(\\ win extra (case "+T+" "+PAY+"))","(\\ win extra (case "+T1.replace('NIL','nil')+" "+PAY+"))")
# c: own returns predicate
v['n2']=base.replace("(case [#equalsData z lock] z)","(case [z lock] z)").replace("error lock)","error [#equalsData lock])")
# d: start inlined for the inputs using listData-free direct walk: tx list opened by the same helper
v['n3']=base.replace("[open (\\ r res (case res [open [open (\\ lock x3 money x4 tl s ","[open (\\ r res tl s (case res [open [open (\\ lock x3 money x4 ")
# e: check first, signers last
CH=chk(T,PAY)
v['n4']=whole("(case "+CH+" error (case sg [start (\\ h t s (case [#equalsData poster h] [(case t s) s] (\\ y lock)))]))%.0s",CH)
# f: T2 with extra
for n,s in v.items():
    assert s!=base,n
    w(n,s)
