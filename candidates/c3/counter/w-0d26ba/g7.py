from g import *
from g5 import SEARCH,OUTS,INS,T,I,HIT
from g6 import OP2
def lay(op=OP2,search=SEARCH,S3="[search addr unit]",numdef="[op (\\ n _ _ [#unIData n])]"):
    K2=f"(\\ v d (case [#equalsData v [#headList ir]] error (case [#subtractInteger (case d num) (case opt num)] error {S3})))"
    K1=f"[op (\\ addr ir _ _ [search addr {K2} {OUTS}])]"
    B=f"(case {T} error [search own {K1} {INS}])"
    b=f"[op [op (\\ ins tr more [op (\\ own opt {B}) {I}])]]"
    return let(let(b,"num",numdef,"search",search),"op",op)
# the loop as the branch of case itself
H2="(\\ a b (case [#equalsData a key] (\\ r (case r [s s] k)) (case b k)))"
BR=f"(\\ key k l [(\\ g (case l [g g] k)) (\\ s [op {H2}])])"
# the same, but S1 and S2 fail on an empty list for free is lost because S3 shares the loop
if __name__=='__main__':
    price("R0",lay()); price("R0h",let(lay().replace('#headList','h'),'h','#headList')); price("R_branch",lay(search=BR))
