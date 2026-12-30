import sys, itertools; sys.path.insert(0,'lab')
import uplc, cost
FIND="""(\\ cmp k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case [#equalsData [cmp h] [cmp z]] z)) (case t [s s])] h))])"""
D=dict(f0="(\\ x (case [#unConstrData x] (\\ _ #headList)))", f1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])",
 ada="[#lookupCoin $ $]", lov="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])", find=FIND, cred="(\\ i [f0 [f0 [f1 i]]])", id="(\\ x x)", ff="(\\ x [f0 [f0 x]])")
DEP=dict(lov=["f1"],cred=["f0","f1"],ff=["f0"])
def build(order, cut, lov=0, cred=0, paid="addr", ff=0, share=0, award=None):
    """order: helper names; the first `cut` go in one letc, the rest are nested lets"""
    V=(lambda x: f"[lov {x}]") if lov else (lambda x: f"[ada [#unValueData [f1 {x}]]]")
    FF=(lambda x: f"[ff {x}]") if ff else (lambda x: f"[f0 [f0 {x}]]")
    C="cred" if cred else ("(\\ i [ff [f1 i]])" if ff else "(\\ i [f0 [f0 [f1 i]]])")
    creator="[cred purpose]" if cred else ("[ff [f1 purpose]]" if ff else "[f0 datum]"); nod=cred or ff
    dl="[f1 [f0 [f1 purpose]]]" if nod else "[f1 datum]"; mark="red" if nod else "datum"
    F="g" if share else "find (\\ x x)"
    OUT=f"(case (case ins (\\ _ #tailList)) [{F} (\\ o (case [funded {V('o')}] {mark} [f0 o])) addr])"
    P={"addr":f"[(\\ _ {FF('addr')}) {OUT}]","out":FF(f"[f0 {OUT}]"),"ctx":f"[(\\ _ [f0 [cred ctx]]) {OUT}]"}[paid]
    body=f"""(case [(case tag (case fields (\\ addr end (case end error [#equalsData {P}])))
      (\\ _ (case fields error [#lessThanEqualsInteger [#unIData {FF('[f0 range]')}] [#unIData {dl}]])))
      (case signers [{F} (\\ x x) {creator}])] unit)"""
    own=f"(case ins [find {C} f0 [f0 purpose]])"
    lets=("" if nod else "datum [f0 [f1 purpose]] ")+f"funded [#lessThanEqualsInteger {V('[f1 '+own+']')}]"+(" g [find (\\ x x)]" if share else "")
    b=f"""(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose _
     (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers (let ({lets}) {body})))))))))))))"""
    n=" ".join(f"{h} {D[h]}" for h in order[cut:]); c=" ".join(f"{h} {D[h]}" for h in order[:cut])
    b=f"(let ({n}) {b})"
    if cut: b=f"(letc ({c}) {b})"
    return f"(\\ ctx {b})"
def orders(names):
    for p in itertools.permutations(names):
        if all(all(d in p[:i] for d in DEP.get(n,[]) ) for i,n in enumerate(p)): yield p
if __name__=="__main__":
    res={}
    for lov,cred,paid,ff,share in itertools.product((0,1),(0,1),("addr","out","ctx"),(0,1),(0,1)):
        if (paid=="ctx" and not cred) or (ff and cred): continue
        names=["f0","f1","find","lov" if lov else "ada"]+["cred"]*cred+["ff"]*ff
        best=None
        for o in orders(names):
            for cut in (0,2,3,4,5):
                if cut>len(names) or any(d in o[:cut] for n in o[:cut] for d in DEP.get(n,[])): continue
                s=build(o,cut,lov,cred,paid,ff,share); t=uplc.parse(s); b=uplc.bits(t)
                key=(uplc.size(t),cut,b)
                if best is None or key<best[0]: best=(key,s,o,cut)
                if cut==0: pass
        r=cost.score(uplc.parse(best[1])); res[(lov,cred,paid,ff,share)]=r
        print(f"lov{lov} cred{cred} paid={paid:4} ff{ff} share{share}: award {r['award']} {r['bytes']}B {r['bits']}b {r['steps']:.1f} steps  {best[2]} cut{best[3]}")
