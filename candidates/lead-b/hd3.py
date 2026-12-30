"""hd.py plus spelling options, every let order and grouping. Targets: <=1719 bits at rt<=3179, or <=1727 bits at rt<=3135."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
OPT=dict(aw=("fst","open","ld","ldopen"),rf=("fst","open","mix"),srch=("walk","own"),lv=("fn","ada"),sig=("case","arg"),neg=("false","tag"),zchk=("z","part"),dlx=("hd","case"),lateat=(0,))
FAST=True
def main(o):
    lovc=lambda x: f"(case {x} lov)" if o['lv']=="fn" else f"[ada [#unValueData [#headList {x}]]]"
    cond=f"(case [#equalsData a w] false [#lessThanEqualsInteger {lovc('or')} {lovc('r')}])" if o['neg']=="false" else f"[#lessThanEqualsInteger {lovc('or')} (case [#equalsData a w] tag {lovc('r')})]"
    G=f"[u (\\ a r {cond})]"
    PAY=f"(case (case [#tailList txr] [search {G}]) rest)"
    B="[#constrData tag [#mkCons creator rest]]"
    A1=f"(case [#equalsData {B} [fst w]] {PAY})" if o['aw']=="fst" else f"[u (\\ wc _ (case [#equalsData {B} wc] {PAY})) w]"
    ck=lambda x:f"(case [#equalsData creator (case [#unConstrData {x}] (\\ ct (case ct #headList #listData)))] {PAY})"
    if o['aw']=="ld": A1=ck("[fst w]")
    if o['aw']=="ldopen": A1=f"[u (\\ wc _ {ck('wc')}) w]"
    AW=f"(case fields (\\ w rest {A1}))"
    dl="[#headList dl]"
    le=lambda st:f"(case [#lessThanEqualsInteger [#unIData {st}] [#unIData {dl}]] fields)"
    LATE=le("[fst [fst [fst range]]]") if o['rf']=="fst" else f"[u [u [u (\\ t _ _ _ {le('t')})]] range]" if o['rf']=="open" else le("[u [u [u (\\ t _ _ _ t)]] range]")
    if o['dlx']=="case": LATE=f"(case dl (\\ d _ {LATE.replace(dl,'d')}))"
    own="cred" if o['zchk']=="z" else "[#equalsData cred]"
    CHK=f"(case (case [#unConstrData red] (\\ tag fields (case tag {AW} {LATE}))) error {own})"
    Z="(\\ z (case [#equalsData z cred] z))" if o['zchk']=="z" else "(\\ z (case [z cred] z))"
    INW=f"[walk (\\ s [u (\\ ref r2 (case r2 [u [u (\\ cred _ or _ t (case [#equalsData ref own] [{Z} (case t [s s])] {CHK}))]]))]) ins]"
    F=f"[(\\ _ (case sg [search [#equalsData creator]])) {INW}]" if o['sig']=="case" else f"[search [#equalsData creator] [#headList sg] {INW}]"
    b=f"(case [#dropList 6 txr] (\\ range sg {F}))"
    b=f"(case opt [u [u (\\ creator dl _ _ {b})]])"
    b=f"(case more [u (\\ own opt _ {b})])"
    return f"[u [u (\\ ins txr rem (case rem (\\ red more {b})))]]"
def defs(o):
    D=dict(u="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))",walk="(\\ f raw (case [#unListData raw] [f f]))")
    if o['lv']=="fn": D['lov']="(\\ v _ [#lookupCoin $ $ [#unValueData v]])"
    else: D['ada']="[#lookupCoin $ $]"
    D['search']="(\\ g [walk (\\ s h t (case [g h] (case t [s s]) (\\ _ unit)))])" if o['srch']=="walk" else "(\\ g raw _ [(\\ y (case [#unListData raw] [y y])) (\\ s h t (case [g h] (case t [s s]) unit))])"
    if o['srch']=="own" and o['sig']=="arg": pass
    if o['aw'] in('fst','ld') or o['rf']=='fst': D['fst']="[u (\\ a _ a)]"
    return D
DEP=dict(search=("walk",),fst=("u",))
def layouts(o):
    D=defs(o); N=list(D); b=main(o)
    dep=lambda n:[d for d in DEP.get(n,()) if d in D and not(n=="search" and o['srch']=="own")]
    cnt=0
    for p in itertools.permutations(N):
        if any(p.index(d)>p.index(n) for n in N for d in dep(n)): continue
        for cuts in itertools.product((0,1),repeat=len(N)-1):
            gs=[[p[0]]]; okk=True
            for n,c in zip(p[1:],cuts):
                if c:
                    if any(d in gs[-1] for d in dep(n)): okk=False; break
                    gs[-1].append(n)
                else: gs.append([n])
            if not okk: continue
            q=b
            for g in reversed(gs): q="["+f"(\\ {' '.join(g)} {q}) "+" ".join(D[n] for n in g)+"]"
            yield q
            cnt+=1
            if FAST and cnt>=3: return
def one(vs):
    o=dict(zip(OPT,vs)); best=None
    if o['lateat']: return None
    for s in layouts(o):
        try: t=named(uplc.parse(s))
        except Exception as e: return ("ERR",repr(e)[:80],o)
        b=bitsof(t)
        if best is None:
            rt=runtime(comp(t))
            if rt is None: return ("FAIL",o)
        if best is None or b<best[1]: best=(0,b,round(rt,1),{k:v for k,v in o.items() if v!=OPT[k][0]},s)
    return (award(best[1],rt),)+best[1:]
if __name__=="__main__":
    R=[r for r in map(one,itertools.product(*OPT.values())) if r]; bad=[r for r in R if r[0] in("ERR","FAIL")]; R=sorted((r for r in R if r[0] not in("ERR","FAIL")),key=lambda r:r[0]); print(len(R),'bad',len(bad),bad[:2]); S=suite(300,5)
    for r in R[:10]: f=comp(named(uplc.parse(r[4]))); print(f"{r[0]:.1f} smooth {5.5*r[1]+r[2]:.1f}",*r[1:4],'diffs',sum(allowed(f,c)!=w for c,w in S))
    print("smooth"); [print(f"{5.5*r[1]+r[2]:.1f} {r[0]:.1f}",*r[1:4]) for r in sorted(R,key=lambda r:5.5*r[1]+r[2])[:14]]
    FAST=False
    globals()['FAST']=False
    top=sorted(R,key=lambda r:5.5*r[1]+r[2])[:4]; Q=[one(tuple({**{k:v[0] for k,v in OPT.items()},**r[3]}.values())) for r in top]; Q.sort(key=lambda r:r[0]); print("full layouts"); [print(f"{r[0]:.1f}",*r[1:4]) for r in Q]
    open('candidates/lead-b/hd3-best.src','w').write(Q[0][4]+"\n")
