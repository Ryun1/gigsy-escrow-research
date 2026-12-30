"""variants of candidates/y0/mix/UNSAFE-pend-11038 (another session's file): chooseList eats (stray fields, other redeemers, range)"""
import itertools,sys,os
sys.path[:0]=['lab/r2','lab']
import uplc
HEAD="""(let (open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])))
[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _
%s
)]]))]))))]])"""
SIG="[#unMapData (case g [search [#equalsData poster]])]"
S="(\\ _ #headList)"
def build(kt,fw,order,guard,refo,mapo):
    LO=f"[open {S} [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
    outs=f"(case txr {S})"
    def pay(t): return f"[search [#equalsData [#constrData {t} [#mkCons w [#mkCons {LO} [#unListData (data 82d87980d87a80)]]]]] {outs}]"
    cred=f"(case [#unConstrData w] {S})" if fw=='case' else 'c'
    if kt: key=f"(case [#unConstrData {cred}] (\\ kt {pay('kt')}))"
    else: key=f"[{pay('tag')} (case [#unConstrData {cred}] #dropList)]"
    if order=='kp': e=f"[#equalsData {key} poster]"
    else: e=f"[#equalsData poster {key}]"
    aw=f"(case {e} #chooseList)"
    if fw=='open': aw=f"[open (\\ c _ {aw}) w]"
    good='fields' if kt else 'tag'
    late="[#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]]"
    rf=f"[open [open [open (\\ s _ _ _ (case {late} {good}))]]]" if refo=='open' else f"(\\ range (case [#lessThanEqualsInteger [#unIData (case [#unConstrData [f [f range]]] {S})] [#unIData [#headList dl]]] {good}))"
    if refo!='open': return None
    d=f"(case tag (case fields (\\ w {aw})) (\\ _ {rf}))" if kt else f"(case fields (\\ w {aw}) (\\ _ {rf}))"
    br=f"(case [#unConstrData red] (\\ tag fields {d}))"
    if mapo=='in':  b=f"(case (dl6) (\\ range g (case [(case {SIG} (\\ _ {br})) range] error unit)))"
    else: # opened record first, the redeemers map pushed in afterwards: tail taken outside
        b=f"(case (dl6) (\\ range g (case [[{br} [#tailList {SIG}]] range] error unit)))"
    return HEAD%b.replace('(dl6)','[#dropList 6 txr]')
if __name__=='__main__':
    for kt,fw,o,m in itertools.product((1,0),('case','open'),('kp','pk'),('in','out')):
        n=f"candidates/x9/UNSAFE-c-{'kt' if kt else 'tag'}-{fw}-{o}-{m}.src"; open(n,'w').write(build(kt,fw,o,0,'open',m)+'\n')
