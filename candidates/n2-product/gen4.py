"""Fourth line: single and paired changes on the shared raw-list walk (x-fx). Prints bits with best pad (pad 1) and run time."""
import sys,itertools
sys.path[:0]=['candidates/n2-product','lab']
import uplc
from gen import firstpad,runtime,comp,named
from fx import V,PUSH
S=V['fx']
def r(s,*ab):
    for a,b in zip(ab[::2],ab[1::2]):
        if s.count(a)!=1: return None
        s=s.replace(a,b)
    return s
O={
'push':lambda s:PUSH(s,"(\\ _ unit)","(\\ _ i i)"),
'lovpart':lambda s:r(s,"(\\ v _ [#lookupCoin $ $ [#unValueData v]])","[#lookupCoin $ $]","(case or lov)","[lov [#unValueData [#headList or]]]","(case r lov)","[lov [#unValueData [#headList r]]]"),
'lovfn':lambda s:r(s,"(\\ v _ [#lookupCoin $ $ [#unValueData v]])","[(\\ p v _ [p [#unValueData v]]) [#lookupCoin $ $]]"),
'nest':lambda s:r(s," fst [u (\\ a _ a)]","","[fst w]","[u (\\ a _ a) w]","(case [#lessThanEqualsInteger [#unIData [fst [fst [fst range]]]] [#unIData [#headList dl]]] fields)","[u [u [u (\\ a _ _ _ (case [#lessThanEqualsInteger [#unIData a] [#unIData [#headList dl]]] fields))]] range]"),
'zeq':lambda s:r(s,"[#equalsData z cred]","[z cred]","error cred","error [#equalsData cred]"),
'inlsearch':lambda s:r(s," search (\\ g [fx (\\ s h t (case [g h] (case t [s s]) (\\ _ unit)))])","","[search [#equalsData creator]]","[fx (\\ s h t (case [#equalsData creator h] (case t [s s]) (\\ _ unit)))]","[search [u (\\ a r (case [#equalsData a w] false [#lessThanEqualsInteger (case or lov) (case r lov)]))]]","[fx (\\ s [u (\\ a r t (case (case [#equalsData a w] false [#lessThanEqualsInteger (case or lov) (case r lov)]) (case t [s s]) (\\ _ unit)))])]"),
}
if __name__=="__main__":
    R=[]
    for k in range(4):
        for c in itertools.combinations(O,k):
            s=S
            for n in c: s=s and O[n](s)
            if not s: continue
            try: t=uplc.parse(s); rt=runtime(comp(named(t))); b=uplc.bits(t)-firstpad(t)+1
            except Exception as e: print(c,repr(e)[:60]); continue
            if rt: R.append((44*(b//8+3)+rt,b,rt,c))
    for x in sorted(R)[:40]: print("%.1f %d %.1f"%x[:3],*x[3])
    print(len(R))
