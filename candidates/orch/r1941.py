"""r1941.py: named form of ramosn's 12,701 with variants."""
import sys,itertools; sys.path.insert(0,'lab'); import uplc,cost
OPEN="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
VAL="(\\ v _ [#lookupCoin $ $ [#unValueData v]])"
WALK="(\\ step raw [(case [#unListData raw] step) step])"
SEARCH="(\\ g [walk (\\ h t s (case [g h] [(case t s) s] (\\ _ unit)))])"
FIRST="[open (\\ a _ a)]"
KEY="(case [#unConstrData [first win]] (\\ kind (case kind #headList #listData)))"
LE="(case [#equalsData a win] false [#lessThanEqualsInteger (case money value) (case p value)])"
def prog(inline=0,extra=0,award=0,lets=None):
    sig="[search [#equalsData poster]]" if inline&1==0 else "[walk (\\ h t s (case [#equalsData poster h] [(case t s) s] (\\ _ unit)))]"
    pay=f"[search [open (\\ a p {LE})]]" if inline&2==0 else f"[walk [open (\\ a p t s (case {LE} [(case t s) s] (\\ _ unit)))]]"
    if award==0: eq=f"(case [#equalsData poster {KEY}] {pay})"
    if award==1: eq=f"(case [#equalsData [#constrData tag [#mkCons poster extra]] [first win]] {pay})"
    aw=f"(\\ win extra (case extra error {eq}))"
    act=f"(case [#unConstrData red] (\\ tag fields (case (case tag [#tailList txr] [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]) (case fields {aw} unit))))"
    row=f"[open (\\ ref res (case res [open [open (\\ lock _ money _ t s (case [#equalsData ref own] [(\\ z (case [#equalsData z lock] z)) [(case t s) s]] (case {act} lock)))]]))]"
    b=f"[(\\ _ (case sg {sig})) [walk {row} ins]]"
    b=f"[open [open (\\ ins txr rem (case rem (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case [#dropList 6 txr] (\\ range sg {b})))]]))]))))]]"
    D={"open":OPEN,"value":VAL,"walk":WALK,"search":SEARCH,"first":FIRST}
    for n in reversed(lets): b=f"[(\\ {n} {b}) {D[n]}]"
    return b
if __name__=="__main__":
    for inline,award in itertools.product(range(4),(0,1)):
        R=[]
        for p in itertools.permutations([n for n in("open","value","walk","search","first") if not(n=="search" and inline==3)]):
            if p.index("open")>p.index("first") or("search" in p and p.index("walk")>p.index("search")): continue
            s=prog(inline,0,award,p)
            try: r=cost.score(uplc.parse(s)); R.append((round(r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721),r['bits'],r['bytes'],round(r['steps'],1),p,s))
            except Exception as e: R.append((1e9,repr(e)[:70],0,0,p,s))
        m=min(R); print(inline,award,m[:4]); open(f'candidates/orch/r1941-{inline}{award}.src','w').write(m[5]+'\n')
