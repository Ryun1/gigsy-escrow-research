"""clean5.py: the shared-walk version (12,769, 1723 bits): scopes, orders and spellings. Target 1719 bits at 356.2 steps."""
import sys,itertools; sys.path.insert(0,'lab'); import uplc,cost
from collections import Counter
D={"open":"(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))","value":"(\\ v _ [#lookupCoin $ $ [#unValueData v]])","first":"[open (\\ a _ a)]",
   "walk":"(\\ f raw (case [#unListData raw] [f f]))","search":"(\\ g [walk (\\ s h t (case [g h] (case t [s s]) (\\ _ unit)))])"}
def build(pos,order,D=D,sigf=0,inl=()):
    def L(i,b):
        for n in reversed([n for n in order if pos.get(n)==i]): b=f"[(\\ {n} {b}) {D[n]}]"
        return b
    LE="[#lessThanEqualsInteger (case money value) (case p value)]"
    pay=f"(case (case [#tailList txr] [search [open (\\ a p (case [#equalsData a win] false {LE}))]]) extra)"
    award=f"(case fields (\\ win extra {L(8,f'(case [#equalsData [#constrData tag [#mkCons poster extra]] [first win]] {L(9,pay)})')}))"
    refund="(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] fields)"
    chk=f"(case (case [#unConstrData red] (\\ tag fields {L(7,f'(case tag {award} {refund})')})) error lock)"
    walkb=f"[walk (\\ s [open (\\ r res (case res [open [open (\\ lock _ money _ tl (case [#equalsData r own] [(\\ z (case [#equalsData z lock] z)) (case tl [s s])] {L(6,chk)}))]]))]) ins]"
    sig="(case sg [search [#equalsData poster]])"
    b=L(5,f"[(\\ _ {sig}) {walkb}]")
    b=L(4,f"(case [#dropList 6 txr] (\\ range sg {b}))"); b=L(3,f"(case opt [open [open (\\ poster dl _ _ {b})]])")
    b=L(2,f"(case more [open (\\ own opt _ {b})])"); b=L(1,f"(case rem (\\ red more {b}))")
    return L(0,f"[open [open (\\ ins txr rem {b})]]")
if __name__=="__main__":
    seen={}
    for order in itertools.permutations(("open","value","first","walk","search")):
        if order.index("open")>order.index("first") or order.index("walk")>order.index("search"): continue
        for v,f,w,s in itertools.product((0,4,5,6,7,8,9),(0,4,5,6,7,8),(0,4,5),(0,4,5)):
            if w>s: continue
            try: t=uplc.parse(build(dict(open=0,value=v,first=f,walk=w,search=s),order)); k=(uplc.bits(t),v,f,w,s)
            except Exception as e: continue
            seen.setdefault(k,order)
    ks=sorted(seen); print(len(ks),sorted(Counter(k[0] for k in ks).items())[:10])
    R=[]
    for k in ks[:120]:
        s=build(dict(open=0,value=k[1],first=k[2],walk=k[3],search=k[4]),seen[k]); r=cost.score(uplc.parse(s)); R.append((r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721,r['bytes'],k,seen[k],round(r['steps'],1),s))
    R.sort(key=lambda r:r[0]); print(*[r[:5] for r in R[:4]],sep='\n'); open('candidates/orch/clean5-best.src','w').write(R[0][5]+'\n')
