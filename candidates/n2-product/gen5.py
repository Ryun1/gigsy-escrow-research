"""Fifth line, on the shared raw-list walk: full product by templates. Prints best with pad 1 (a lower bound on bits)."""
import sys,itertools
sys.path[:0]=['candidates/n2-product','lab']
import uplc
from gen import firstpad,runtime,comp,named
OPT=dict(push=(0,1),test=("cons","ld"),fst=("let","inline","winopen"),order=("tag","fields"),val=("fn","part","fnpart"),z=("cred","eq"),srch=("let","inline"),walk=("raw","list"))
def text(o,place=None):
    P=o['push']; raw=o['walk']=="raw"
    F="(\\ _ i i)" if P else "(\\ _ unit)"
    ul=lambda x:x if raw else f"[#unListData {x}]"
    L=lambda t:f"(case {t} [s s])" if raw else f"[fx s {t}]"
    d={}
    d['u']="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
    d['fx']="(\\ q raw (case [#unListData raw] [q q]))" if raw else "(\\ q l (case l [q q]))"
    if o['val']=="part": d['lov']="[#lookupCoin $ $]"; v=lambda x:f"[lov [#unValueData [#headList {x}]]]"
    else:
        d['lov']="(\\ v _ [#lookupCoin $ $ [#unValueData v]])" if o['val']=="fn" else "[(\\ p v _ [p [#unValueData v]]) [#lookupCoin $ $]]"; v=lambda x:f"(case {x} lov)"
    G=f"(case [#equalsData a w] false [#lessThanEqualsInteger {v('or')} {v('r')}])"
    if o['srch']=="let":
        d['search']=f"(\\ g [fx (\\ s h t (case [g h] {L('t')} {F}))])" if raw else f"(\\ g raw [fx (\\ s h t (case [g h] {L('t')} {F})) [#unListData raw]])"
        OUT=f"(case [#tailList txr] [search [u (\\ a r {G})]])"; SIG="(case sg [search [#equalsData creator]])"
    else:
        e=(lambda q:q) if raw else (lambda q:f"(\\ raw {q[:-1]} [#unListData raw]])")
        OUT="(case [#tailList txr] %s)"%e(f"[fx (\\ s [u (\\ a r t (case {G} {L('t')} {F}))])]"); SIG="(case sg %s)"%e(f"[fx (\\ s h t (case [#equalsData creator h] {L('t')} {F}))]")
    if P: SIG=f"[{SIG} unit]"
    if o['fst']=="let": d['fst']="[u (\\ a _ a)]"
    X=OUT if P else f"(case {OUT} rest)"
    if o['order']=="fields": X=f"(case tag {X})"
    T=(lambda c:f"[#equalsData [#constrData tag [#mkCons creator {'nil' if P else 'rest'}]] {c}]") if o['test']=="cons" else (lambda c:f"[#equalsData creator (case [#unConstrData {c}] (\\ c (case c #headList #listData)))]")
    A=f"[u (\\ k _ (case {T('k')} {X})) w]" if o['fst']=="winopen" else f"(case {T('[fst w]' if o['fst']=='let' else '[u (\\ a _ a) w]')} {X})"
    AW="(\\ w %s)"%A if P else "(\\ w rest %s)"%A
    ret="tag" if o['order']=="fields" else "fields"
    LE=lambda x:f"(case [#lessThanEqualsInteger [#unIData {x}] [#unIData [#headList dl]]] {ret})"
    R=LE("[fst [fst [fst range]]]") if o['fst']=="let" else "[u [u [u (\\ a _ _ _ %s)]] range]"%LE("a")
    RES=f"(case fields {AW} {R})" if o['order']=="fields" else f"(case tag (case fields {AW}) {R})"
    # fields-first: refund yields tag (1 -> cred), award yields the leftover list (nil -> cred)
    zz,eq=("cred","[#equalsData z cred]") if o['z']=="cred" else ("[#equalsData cred]","[z cred]")
    HIT=f"(case (case [#unConstrData red] (\\ tag fields {RES})) error {zz})"
    IN=f"[fx (\\ s [u (\\ ref r (case r [u [u (\\ cred _ or _ t (case [#equalsData ref own] [(\\ z (case {eq} z)) {L('t')}] {HIT}))]]))]) {ul('ins')}]"
    b=f"[u [u (\\ ins txr rem (case rem (\\ red more (case more [u (\\ own opt _ (case opt [u [u (\\ creator dl {'nil' if P else '_'} _ (case [#dropList 6 txr] (\\ range sg [(\\ _ {SIG}) {IN}])))]]))]))))]]"
    for n in reversed(place or list(d)): b=f"(let ({n} {d[n]}) {b})"
    return b
def orders(o):
    n=["u","fx","lov"]+(["search"] if o['srch']=="let" else [])+(["fst"] if o['fst']=="let" else [])
    for p in itertools.permutations(n):
        if ("fst" in n and p.index("u")>p.index("fst")) or ("search" in n and p.index("fx")>p.index("search")): continue
        yield p
if __name__=="__main__":
    R=[]; K=list(OPT)
    for c in itertools.product(*OPT.values()):
        o=dict(zip(K,c)); t=uplc.parse(text(o)); rt=runtime(comp(named(t))); assert rt,o
        b=uplc.bits(t)-firstpad(t)+1; R.append((44*(b//8+3)+rt,b,rt,c))
    R.sort(); print(len(R),"products")
    for x in R[:25]: print("%.1f %d %.1f"%x[:3],*x[3])
    print("least bits:"); [print("%.1f %d %.1f"%x[:3],*x[3]) for x in sorted(R,key=lambda x:x[1:3])[:8]]
    fr=[];m=1e9
    for x in sorted(R,key=lambda x:x[1:3]):
        if x[2]<m-.01: m=x[2]; fr.append("%d/%.0f/%.0f"%(x[1],x[2],x[0]))
    print("front bits/run/award:",*fr)
    seen=set(); k=0
    for x in R[:20]:
        o=dict(zip(K,x[3])); best=min((uplc.bits(uplc.parse(text(o,p))),p) for p in orders(o)); k+=1
        open(f'candidates/n2-product/v{k:02d}.src','w').write(text(o,best[1])); print(k,best[0],x[1])
