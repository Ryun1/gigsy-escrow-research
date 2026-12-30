"""Recursion shapes x result conventions x call sites, all priced with lab/cost.py (12 priced awards + 4 refunds must pass).
Run from the repo root: python3 candidates/r2-recur/gen.py"""
import sys, itertools; sys.path.insert(0,'lab')
import uplc, cost, ctx
F0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
CRED="(\\ i [f0 [f0 [f1 i]]])"
# fixpoint skeletons: (body builder with REST expression) ; L is the builtin list
def fix(kind, L, body, nil=None):
    n = f" {nil}" if nil else ""
    if kind=="ws":  return f"[(\\ w (case {L} [w w]{n})) (\\ s h t {body(f'(case t [s s]{n})')})]"
    if kind=="dup": return f"(case {L} [(\\ x [x x]) (\\ s h t {body(f'(case t [s s]{n})')})]{n})"
    if kind=="list":return f"[(\\ x [x x]) (\\ s l (case l (\\ h t {body('[s s t]')}){n})) {L}]"
    if kind=="wlist":return f"[(\\ w [w w {L}]) (\\ s l (case l (\\ h t {body('[s s t]')}){n}))]"
    if kind=="caseself":  # recursion passes the list first, itself second
        return f"[(\\ w [w {L} w]) (\\ l s (case l (\\ h t {body('[s t s]')}){n}))]"
    if kind=="constr": # self application through constr/case
        return f"(case {L} (case (constr 0 (\\ s h t {body(f'(case t [s s]{n})')})) (\\ x [x x])){n})"
    if kind=="thunk": # recursion as a delayed self
        return f"[(\\ w (case {L} [w w]{n})) (\\ s h t [(\\ r {body('!r')}) (~ (case t [s s]{n}))])]"
    raise KeyError(kind)
SK=["ws","dup","list","wlist","caseself","constr","thunk"]
U="[#unListData raw]"
def prog(find, inp, outk, sig, lets="", own="f1", O=2, fall="purpose", order=0, fin="unit", outs=None, sigwrap="{}", pre=""):
    """assemble the whole script around a find"""
    d=dict(f0=F0,f1=F1,find=find,ada="[#lookupCoin $ $]")
    base="f0 {f0} f1 {f1} find {find} ada {ada}" if order==0 else "ada {ada} f0 {f0} f1 {f1} find {find}"
    base=base.format(**d)
    val=inp
    for _ in range(1 if own=="f1" else 2): val=f"[f1 {val}]"
    if not outs: outs=f"(case fields [find {outk}] {fall})"
    o=f"(case (case tag (case ins (\\ _ #tailList)) [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]) {outs})"
    for _ in range(O): o=f"[f0 {o}]"
    core=f"(case [#equalsData {o} {sig}] {fin})"
    body=f"(let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData {val}]]]) {core})" if not pre else pre.replace("@CORE",core)
    return f"""(\\ ctx (let ({base}{lets}) (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers {body}))))))))))))))"""
K="(\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))"
def chk(a,b): return f"[#equalsData {a} {b}]"
OUTH="[f0 [f0 [f1 h]]]"
V={}
SIG="(case signers [find (\\ x x) [f0 datum] true])"
for sk in SK:
    for o in (0,1):
        cur=lambda R:f"(case [#equalsData [k h] v] [(\\ z (case c (case {chk(OUTH,'[f0 [f0 z]]')} z) z)) {R}] (case c [f1 h] v))"
        V[f"current/{sk}/{o}"]=prog(f"(\\ k v c raw _ {fix(sk,U,cur)})","(case ins [find f0 [f0 purpose] false])",K,SIG,order=o)
        miss=lambda R:f"(case [#equalsData [k h] v] [(\\ z (case (case c {chk(OUTH,'[f0 [f0 z]]')} false) z)) {R}] (case c [f1 h] v))"
        V[f"check-first/{sk}/{o}"]=prog(f"(\\ k v c raw _ {fix(sk,U,miss)})","(case ins [find f0 [f0 purpose] false])",K,SIG,order=o)
        # always return the element
        reth=lambda R:f"(case [#equalsData [k h] v] [(\\ z (case c (case {chk(OUTH,'[f0 [f0 [f1 z]]]')} z) z)) {R}] h)"
        V[f"return-h/{sk}/{o}"]=prog(f"(\\ k v c raw _ {fix(sk,U,reth)})","(case ins [find f0 [f0 purpose] false])",K,SIG,own="f1f1",O=3,fall="range",order=o)
        # k is a two-argument test
        kbin=lambda R:f"(case [k h v] [(\\ z (case c (case {chk(OUTH,'[f0 [f0 z]]')} z) z)) {R}] (case c [f1 h] v))"
        V[f"k-two-arg/{sk}/{o}"]=prog(f"(\\ k v c raw _ {fix(sk,U,kbin)})","(case ins [find (\\ i [#equalsData [f0 i]]) [f0 purpose] false])",
            "(\\ o (case [funded [ada [#unValueData [f1 o]]]] (\\ _ false) [#equalsData [f0 o]]))","(case signers [find #equalsData [f0 datum] true])",order=o)
        # one predicate instead of key + value
        pred=lambda R:f"(case [p h] [(\\ z (case c (case {chk(OUTH,'[f0 [f0 z]]')} z) z)) {R}] (case c [f1 h] h))"
        V[f"predicate/{sk}/{o}"]=prog(f"(\\ p c raw _ {fix(sk,U,pred)})","(case ins [find (\\ i [#equalsData [f0 i] [f0 purpose]]) false])",None,"(case signers [find [#equalsData [f0 datum]] true])",
            O=3,fall="range",outs="(case fields (\\ a [find (\\ o (case [funded [ada [#unValueData [f1 o]]]] false [#equalsData [f0 o] a]))]) range)",order=o)
        # the check compares g h with g z for every search; g is harmless for outputs (= k) and signers (= id). The leftover fields checked apart.
        gchk=lambda R:f"(case [#equalsData [k h] v] [(\\ z (case {chk('[g h]','[g z]')} z)) {R}] h)"
        V[f"g-check/{sk}/{o}"]=prog(f"(\\ g k v raw _ {fix(sk,U,gchk)})",f"(case ins [find {CRED} f0 [f0 purpose]])",None,"(case signers [find (\\ x x) (\\ x x) [f0 datum]])",
            own="f1f1",O=3,fall="range",outs=f"(case fields (\\ a e (case e error [(\\ k [find k k a]) {K}])) range)",order=o)
        # step function: per search p gets element and delayed rest
        step=lambda R:f"[p h (~ {R})]"
        V[f"step-fn/{sk}/{o}"]=prog(f"(\\ p raw _ {fix(sk,U,step)})",f"(case ins [find (\\ h r (case [#equalsData [f0 h] [f0 purpose]] [(\\ z (case {chk(OUTH,'[f0 [f0 z]]')} z)) !r] [f1 h]))])",None,
            "(case signers [find (\\ h r (case [#equalsData h [f0 datum]] !r h))])",
            outs="(case fields (\\ a e (case e error [find (\\ o r (case (case [funded [ada [#unValueData [f1 o]]]] false [#equalsData [f0 o] a]) !r a))])) purpose)",order=o)
        # own found -> search what follows for a second lock; the final result is that search (empty -> unit). Matches return the list from the match on.
        if sk in("list","wlist","caseself"):
            tail=lambda R:f"(case [#equalsData [k h] v] {R} l)"
            pre=f"(case (case ins [find f0 [f0 purpose]]) (\\ own rest (let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData [f1 [f1 own]]]]]) @CORE)))"
            outs=f"(case (case fields (\\ a e (case e error [find {K} a])) (\\ _ _ [#unListData [#headList ins]])) (\\ o _ [f0 o]))"
            outs=f"(case fields (\\ a e (case e error (\\ b g (case [find {K} a b g] (\\ o _ [f0 o]))))) (\\ _ _ purpose))".replace("(\\ _ _ purpose)","purpose")
            V[f"tail-search/{sk}/{o}"]=prog(f"(\\ k v raw _ {fix(sk,U,tail,'unit')})","x",None,"[#headList (case signers [find (\\ x x) [f0 datum]])]",outs=outs,pre=pre,
                fin=f"[find {CRED} [f0 [f0 [f1 own]]] [#listData rest] rest]",order=o)
    # one walk whose key and value change once own is found
    V[f"two-phase"]=prog("(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w k v] unit)) (\\ s k v h t (case [#equalsData [k h] v] (case t [s s k v] unit) (case c (case ((case t [(\\ g [s s g [g h]]) CREDX] unit)) [f1 h]) v)))])".replace("((case","(case").replace("unit)) [f1","unit) [f1").replace("CREDX",CRED),
        "(case ins [find f0 [f0 purpose] false])",K,SIG)
rows=[]; bad=[]
from pathlib import Path
for n,s in V.items():
    try:
        t=uplc.parse(s); r=cost.score(t)
        for c in ctx.REFUNDS: assert uplc.evaluate(t,c)[0]==("unit",())
        rows.append((r["award"],r["bits"],r["steps"],r["bytes"],n,s))
    except (uplc.Fail,AssertionError,NameError,IndexError) as e: bad.append((n,type(e).__name__,str(e)))
if __name__=="__main__":
    print(len(V),"shapes",len(rows),"valid")
    best={}
    for r in sorted(rows): best.setdefault(r[4].split("/")[0],r)
    for r in sorted(rows)[:14]: print(f"{r[0]} {r[1]} bits {r[2]:.1f} steps  {r[4]}")
    print("-- best per family")
    for f,r in best.items():
        print(f"{r[0]} {r[1]} bits {r[2]:.1f} steps {r[3]} bytes  {r[4]}"); Path(f"candidates/r2-recur/{f}.src").write_text(r[5]+"\n")
    for b in bad: print("BAD",b)
