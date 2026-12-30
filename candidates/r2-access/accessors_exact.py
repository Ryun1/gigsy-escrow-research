"""One-at-a-time plumbing swaps on gigsy-217, exact price and a refund/award sanity run."""
import sys; sys.path.insert(0,"lab")
import uplc,cost,ctx
S=__import__("re").sub(r"\s+"," ",open("candidates/r2-ledger/exact-red.src").read()).replace("(case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)","(case (case c [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] unit) z)").replace("(datum [f0 [f1 purpose]] funded [","(datum [f0 [f1 purpose]] funded [")
F0=r"(\ x (case [#unConstrData x] (\ _ #headList)))"; F1=r"(\ x [#headList (case [#unConstrData x] (\ _ #tailList))])"
CT=r"(case (case [#unConstrData ctx] #dropList) (\ tx rem (case rem (\ red more (case more (\ purpose nil"
def rep(*ps,s=S):
    for a,b in ps:
        assert a in s,a; s=s.replace(a,b)
    return s
defs=f"f0 {F0} f1 {F1}"
K=r"(\ o (case [funded [ada [#unValueData [f1 o]]]] red [f0 o]))"
V={
"record":S,
"fn: one accessor nth n x, f0/f1 = [nth 0]/[nth 1]":rep((defs,r"nth (\ n x [#headList (case [#unConstrData x] (\ _ [#dropList n]))]) f0 [nth 0] f1 [nth 1]")),
"fn2: nth n over fields list, partial":rep((defs,r"nth (\ n x [#headList [#dropList n (case [#unConstrData x] (\ _ l l))]]) f0 [nth 0] f1 [nth 1]")),
"via: at p x = p(fields), f0=[at head]":rep((defs,r"at (\ p x (case [#unConstrData x] (\ _ p))) f0 [at #headList] f1 (\ x [#headList [at #tailList x]])")),
"via2: f1 = at with case continuation":rep((defs,r"at (\ p x (case [#unConstrData x] (\ _ p))) f0 [at #headList] f1 [at (\ l (case l (\ _ #headList)))]")),
"cps: op x k = k head tail":rep((defs,r"op (\ k x (case (case [#unConstrData x] (\ _ l l)) k)) f0 [op (\ h _ h)] f1 [op (\ _ #headList)]")),
"cps, only f1 from op":rep((defs,f"op "+r"(\ k x (case (case [#unConstrData x] (\ _ l l)) k))"+f" f0 {F0} f1 "+r"[op (\ _ #headList)]")),
"fields helper g, f0/f1 on it":rep((defs,r"g (\ x (case [#unConstrData x] (\ _ l l))) f0 (\ x [#headList [g x]]) f1 (\ x [#headList [#tailList [g x]]])")),
"fields helper g also opens ctx":rep((defs,r"g (\ x (case [#unConstrData x] (\ _ l l))) f0 (\ x [#headList [g x]]) f1 (\ x [#headList [#tailList [g x]]])"),(r"(case (case [#unConstrData ctx] #dropList)",r"(case [g ctx]")),
"payout predicate opens o by case":rep((K,r"(\ o (case (case [#unConstrData o] #dropList) (\ a r (case [funded [ada [#unValueData [#headList r]]]] red a))))")),
"datum opened by case into key and tail":rep((r"(let (datum [f0 [f1 purpose]] funded",r"(case (case [#unConstrData [f0 [f1 purpose]]] #dropList) (\ key r (let (funded"),("[f0 datum]","key"),("[f1 datum]","[#headList r]"),("nil]]] unit))","nil]]] unit))))")),
"purpose opened by case into ref and rest":rep((r"(case more (\ purpose nil",r"(case (case [#unConstrData [#headList more]] (\ _ l l)) (\ ref some"),("[f0 purpose]","ref"),("[f1 purpose]","[#headList some]"),("] purpose))","] range))")),
"tx fields: inputs and rest bound once":rep((r"(\ zero ins (case [#dropList 7 ins] (\ range signers",r"(\ zero ins (case ins (\ inp rest (case [#dropList 6 rest] (\ range signers"),(r"(case ins (\ _ #tailList))","[#tailList rest]"),("(case ins [find f0 [f0 purpose] false])","[find f0 [f0 purpose] false inp rest]"),("unit))","unit))))")),
"ctx: tx by f0, tailList opener":rep((CT,r"(case (case [#unConstrData ctx] (\ _ #tailList)) (\ red more (case more (\ purpose nil"),("[#unConstrData tx]","[#unConstrData [f0 ctx]]"),("unit))","unit)")),
"deadline inside: let key instead of datum":rep(("(let (datum [f0 [f1 purpose]]","(let (datum [f0 [f1 purpose]] key [f0 datum]"),("(\\ x x) [f0 datum]","(\\ x x) key")),
"signers search without id (k applied by caller: f0 of nothing)":None,
"cred of h and z through one local function":rep(("[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]]",r"[(\ q [#equalsData [q [f1 h]] [q z]]) (\ y [f0 [f0 y]])]")),
"self-applied f0 twice (\\y y y style ff)":rep((defs,defs+r" ff [(\ g x [g [g x]]) f0]"),("[f0 [f0 [f1 h]]]","[ff [f1 h]]"),("[f0 [f0 z]]","[ff z]"),("[f0 [f0 [f0 range]]]","[ff [f0 range]]")),
}
import re
for n,s in V.items():
    if not s: continue
    d=s.count("(")-s.count(")")
    if d>0: s=s.rstrip()+")"*d
    elif d<0: s=s.rstrip()[:d]
    try:
        t=uplc.parse(s); mb=min(uplc.bits(t,24+k)-k for k in range(8)); r=cost.score(t); ref=all(uplc.evaluate(t,c)[0]==("unit",()) for c in ctx.REFUNDS)
        ex=r["mem"]*.0577+r["cpu"]*.0000721
        print(f"{(mb//8+3)*44+ex:8.1f} smooth {mb*5.5+ex:8.1f} {mb:5} bits {mb//8+3} B {r['steps']:6.1f} steps  refunds {'ok' if ref else 'FAIL'}  {n}")
    except Exception as e: print("   ERR",type(e).__name__,str(e)[:60],n)
