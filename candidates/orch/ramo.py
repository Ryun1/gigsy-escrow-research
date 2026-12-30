"""Variants of ramosn's 221-byte design (issuecomment-8160557332) with small choices and every let placement, priced."""
import sys, itertools; sys.path.insert(0,'lab')
import uplc, cost
def build(lov, credf, own, first, lets):
    L = lambda n: lets.get(n)
    op = "(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
    cr = {0:"[open (\\ c _ (case [#unConstrData c] (\\ t (case t #headList #listData))))]"}[credf]
    find = "(\\ k v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [k (\\ key rest (case [#equalsData key v] (case rest (case c (\\ o _ t [(\\ z (case [#equalsData [cred o] [cred z]] z)) (case t [s s])]) [s s])) (\\ _ (case c [#headList rest] v))))])])"
    ada = "[#lookupCoin $ $]"
    if lov==0: V=lambda l:f"[ada [#unValueData [#headList {l}]]]"; O=lambda o:f"[ada [#unValueData [open (\\ _ #headList) {o}]]]"; ad=("ada",ada)
    if lov==1: V=lambda l:f"[lv {l}]"; O=lambda o:f"[open (\\ _ lv) {o}]"; ad=("lv","(\\ l [#lookupCoin $ $ [#unValueData [#headList l]]])")
    if lov==2: V=lambda l:f"[lv {l}]"; O=lambda o:f"[open (\\ _ lv) {o}]"; ad=("lv",f"[(\\ a l [a [#unValueData [#headList l]]]) {ada}]")
    defs = {"open":op,"cred":cr,"find":find,ad[0]:ad[1]}
    def at(i,b):
        ns=[n for n in lets[i]] if i in lets else []
        for n in reversed([x if x!="ada" else ad[0] for x in ns]): b=f"[(\\ {n} {b}) {defs[n]}]"
        return b
    F = {0:"(case [#unConstrData [cred range]] (\\ _ #headList))",1:"[open (\\ a _ a) [cred range]]"}[first]
    fd = f"[#lessThanEqualsInteger {O('[find open ref false ins]')}]"
    body = f"""(case [#equalsData [cred (case (case tag [#tailList txr] [#lessThanEqualsInteger [#unIData {F}] [#unIData [#headList dl]]]) (case fields [find (\\ j [open (\\ a more [j (case [funded {V('more')}] cre a)])])] range))] (case sg [find (\\ x x) cre true])] unit)"""
    body = at(5,f"[(\\ funded {body}) {fd}]")
    b = f"(\\ cre dl _ _ _ {at(4,f'(case [#unConstrData red] (\\ tag fields (case [#dropList 6 txr] (\\ range sg {body}))))')})"
    b = f"(case more [open (\\ ref dopt {at(3,f'(case dopt [open [open {b}]])')})])"
    b = f"(case crest (\\ red more {at(2,b)}))"
    b = f"[open [open (\\ ins txr crest {at(1,b)})]]"
    return at(0,b)
def price(s):
    r=cost.score(uplc.parse(s)); return (r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721,r['bits'],round(r['steps'],1),r['bytes'])
R=[]
for lov,first in itertools.product((0,1,2),(0,1)):
    for i in range(6):
        for perm in itertools.permutations(("open","cred","find","ada") if i==0 else ("open","cred","find")):
            if not perm.index("open")<perm.index("cred")<perm.index("find"): continue
            lets={0:perm}
            if i: lets[i]=("ada",)
            s=build(lov,0,0,first,lets); R.append((*price(s),lov,first,lets,s))
R.sort(key=lambda r:r[0])
for r in R[:8]: print(*r[:7])
print('ramosn form:',min(r[:4] for r in R if r[4]==0 and r[5]==0))
for i,r in enumerate(R[:3]): open(f'candidates/orch/ramo-{i}.src','w').write(r[7]+'\n')
