D='candidates/n2-cleanroom/'
OP="open (\\ k x (case [#unConstrData x] (\\ n fs (case fs k))))"
FI="first [open (\\ a b a)]"
VA="value (\\ v y [#lookupCoin $ $ [#unValueData v]])"
ST="start (\\ p raw [(case [#unListData raw] p) p])"
SE="search (\\ g [start (\\ h t s (case [g h] [(case t s) s] FOUND))])"
T1="[#equalsData [#constrData tag [#mkCons poster NIL]] [first win]]"
T2="[#equalsData poster (case [#unConstrData [first win]] (\\ ct (case ct #headList #listData)))]"
LE="[#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]"
PR="(case [#equalsData a win] false [#lessThanEqualsInteger (case money value) (case p value)])"
def whole(sig,chk,final="error lock",search=None):
    defs=[OP,FI,VA,ST]+([search] if search else [])
    own="(case opt [open [open (\\ poster dl nil x2 (case [#dropList 6 txr] (\\ range sg %s)))]])"%(sig%("(case %s %s)"%(chk,final)))
    L="[start [open (\\ r res (case res [open [open (\\ lock x3 money x4 tl s (case [#equalsData r own] [(\\ z (case [#equalsData z lock] z)) [(case tl s) s]] %s))]]))] ins]"%own
    return "(let (%s) [open [open (\\ ins txr rem (case rem (\\ red more (case more [open (\\ own opt pp [(\\ w1 unit) %s])]))))]])\n"%(" ".join(defs),L)
SIG="(case sg [start (\\ h t s (case [#equalsData poster h] [(case t s) s] (\\ y %s)))])"
PAY="[start [open (\\ a p tp s (case "+PR+" [(case tp s) s] (\\ y extra)))]]"
def chk(T,pay): return "(case [#unConstrData red] (\\ tag fields (case (case tag [#tailList txr] %s) (case fields (\\ win extra (case %s %s)) fields))))"%(LE,T,pay)
def w(n,s): open(D+n+'.src','w').write(s)
if __name__=='__main__':
    w('m1',whole(SIG,chk(T1.replace('NIL','extra'),PAY)))
    w('m2',whole(SIG,chk(T2,PAY)))
    # e form: shared search, found (\y r r)
    F=SE.replace('FOUND',"(\\ y r r)")
    P=PAY2="[search [open (\\ a p %s)]]"%PR
    SG="[(case sg [search [#equalsData poster]]) %s]"
    # extra arrives after win: flow order is (outs head, outs tail) so extra is bound; found must return it
    w('m3',whole(SG,chk(T1.replace('NIL','extra'),"(\\ oh ot [search [open (\\ a p %s)] oh ot extra])"%PR),search=F))
