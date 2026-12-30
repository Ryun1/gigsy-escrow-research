"""candidates/orch/clean4.py with the shared walk starter added."""
import sys
r"""clean4.py: every scope for every definition in the shared-search version, to win the padding of the empty bytestrings."""
import sys,itertools; sys.path.insert(0,'lab'); import uplc,cost
from collections import Counter
OPEN="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
D={"each":"(\\ l raw (case [#unListData raw] [l l]))","open":OPEN,"value":"(\\ v _ [#lookupCoin $ $ [#unValueData v]])","first":"[open (\\ a _ a)]","search":None}
S1=S2="(\\ g [each (\\ s h t (case [g h] (case t [s s]) (\\ _ unit)))])"
# scopes 0..9, outer to inner; only the ones run once per transaction
def build(pos,order,sv,awd):
    def L(i,b):
        for n in reversed([n for n in order if pos[n]==i]): b=f"[(\\ {n} {b}) {(S1 if sv==0 else S2) if n=='search' else D[n]}]"
        return b
    LE="[#lessThanEqualsInteger (case money value) (case p value)]"
    pay=f"(case (case [#tailList txr] [search {L(11,'[open (\\\\ a p (case [#equalsData a win] false '+LE+'))]')}]) extra)".replace('\\\\','\\')
    eqb="[#equalsData [#constrData tag [#mkCons poster extra]] [first win]]"
    award=f"(case fields (\\ win extra {L(8,f'(case {eqb} {L(10,pay)})')}))"
    refund="(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] fields)"
    chk=f"(case (case [#unConstrData red] (\\ tag fields {L(7,f'(case tag {award} {refund})')})) error lock)"
    walk=f"[each (\\ s [open (\\ r res (case res [open [open (\\ lock _ money _ tl (case [#equalsData r own] [(\\ z (case [#equalsData z lock] z)) (case tl [s s])] {L(6,chk)}))]]))]) ins]"
    b=L(5,f"[(\\ _ (case sg [search [#equalsData poster]])) {walk}]")
    b=L(4,f"(case [#dropList 6 txr] (\\ range sg {b}))")
    b=L(3,f"(case opt [open [open (\\ poster dl _ _ {b})]])")
    b=L(2,f"(case more [open (\\ own opt _ {b})])")
    b=L(1,f"(case rem (\\ red more {b}))")
    return L(0,f"[open [open (\\ ins txr rem {b})]]")
seen={}; n=0
for order in itertools.permutations(("open","value","first","search","each")):
    if order.index("open")>order.index("first") or order.index("each")>order.index("search"): continue
    for v,f,s,sv in itertools.product((0,1,2,3,4,5,6,7,8,10,11),(0,2,5,7,8),(0,3,5),(0,1,3,5)):
        if sv>s: continue
        n+=1
        try: t=uplc.parse(build(dict(open=0,value=v,first=f,search=s,each=sv),order,sv,0)); b=uplc.bits(t)
        except Exception as e: seen.setdefault(('err',repr(e)[:60]),(v,f,s)); continue
        k=(b,v,f,s,sv)
        if k not in seen: seen[k]=(order,)
ks=sorted(k for k in seen if k[0]!='err'); print(n,len(ks),[k for k in seen if k[0]=='err'][:3],'bits:',sorted(Counter(k[0] for k in ks).items())[:8])
R=[]
for k in ks[:12]:
    s=build(dict(open=0,value=k[1],first=k[2],search=k[3],each=k[4]),seen[k][0],k[4],0); r=cost.score(uplc.parse(s)); R.append((r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721,r['bytes'],k,seen[k][0],round(r['steps'],1),s))
R.sort(key=lambda r:r[0]); print(*[r[:5] for r in R[:5]],sep='\n'); open('candidates/n2-punning/s3-scope.src','w').write(R[0][5]+'\n')
