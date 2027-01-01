from g import *
from g5 import SEARCH,OUTS,INS,T,I,HIT
OP2="(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))"
import g5
def base(op=OP2,H='#headList',hl=0,num=0,search=SEARCH,s3="[search addr unit]",glast=0):
    sub=lambda a,b:f"(case [#subtractInteger {a} {b}] error {s3})"
    if num: K2=f"(\\ v d (case [#equalsData v [{H} ir]] error {sub('[num d]','[num opt]')}))"
    else: K2=f"(\\ v d (case [#equalsData v [{H} ir]] error (case d [op (\\ m _ _ {sub('[#unIData m]','[#unIData n]')})])))"
    K1=f"[op (\\ addr ir _ _ [search addr {K2} {OUTS}])]"
    B=f"(case {T} error [search own {K1} {INS}])"
    if num: b=f"[op [op (\\ ins tr more [op (\\ own opt {B}) {I}])]]"
    else: b=f"[op [op (\\ ins tr more [op (\\ own opt (case opt [op (\\ n _ _ {B})])) {I}])]]"
    b=let(b,"search",search,*(("num","(\\ l (case l [op (\\ n _ _ [#unIData n])]))") if num else ()))
    b=let(b,"op",op)
    if hl: b=let(b.replace('#headList','h'),'h','#headList')
    return b
if __name__=='__main__':
  for n in (0,1):
    for hl in (0,1): price(f"Q{n}{hl}",base(num=n,hl=hl))
