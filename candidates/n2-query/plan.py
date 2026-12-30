"""Query-plan enumerator: anti-join x row convention x payout join x self-award x guard placement x reader sharing.
Every plan is written out in full and priced exactly (lab/cost.py: bits, steps, equalsData calls). plan.py [N] [--write]"""
import sys, itertools
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab"),str(R/"candidates/n1-tools"),str(R/"candidates/auto")]
import uplc, cost
HERE=Path(__file__).resolve().parent
F0="f0 (\\ x (case [#unConstrData x] (\\ _ #headList)))"
F1="f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
WALK="[(\\ w (case [#unListData raw] [w w])) (\\ s h t %s)]"
# unwinding check used by the flagged scans
FIND={
 "flag":  "find (\\ k v c raw _ "+WALK%"(case [#equalsData [k h] v] [(\\ z (case (case c [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] unit) z)) (case t [s s])] (case c [f1 h] v))"+")",
 "row":   "find (\\ k v raw _ "+WALK%"(case [#equalsData [k h] v] (case t [s s]) h)"+")",
}
CR="cred (\\ i [f0 [f0 [f1 i]]])"; CO="cred (\\ o [f0 [f0 o]])"
def plans():
  for anti,pay,self_,datum_,lov in itertools.product(["unwind","quad","quadO","guardfirst","double","doubleref","doubleO"],["mark","after"],["final","insig","inout"],["let","inline"],["ada","lov"]):
    flag = anti=="unwind"; conv="flag" if flag else "row"
    lets=[F0,F1]
    if anti in("quad","guardfirst","double","doubleref"): lets.append(CR)
    if anti in("quadO","doubleO"): lets.append(CO)
    lets.append(FIND[conv])
    if lov=="ada": lets.append("ada [#lookupCoin $ $]"); A=lambda o:f"[ada [#unValueData [f1 {o}]]]"
    else: lets.append("lov (\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"); A=lambda o:f"[lov {o}]"
    ref="[f0 purpose]"; pre=[]; wrapg=None
    c="cred" ; ci=lambda i:f"[cred {i}]"
    ko="cred"
    if anti in("quadO","doubleO"): ci=lambda i:f"[cred [f1 {i}]]"; ko="(\\ i [cred [f1 i]])"
    if anti=="unwind": own=f"(case ins [find f0 {ref} false])"          # returns the output
    elif anti in("quad","quadO"): own=f"[f1 (case ins [find (\\ h [f0 (case ins [find {ko} {ci('h')}])]) {ref}])]"
    elif anti=="guardfirst":                                            # selection on ref first, inner scan only for the lock's own row
      own=f"[f1 (case ins [find (\\ h (case [#equalsData [f0 h] {ref}] red [f0 (case ins [find cred [cred h]])])) {ref}])]"
    else:
      pre=["own",f"(case ins [find f0 {ref}])"]
      y=f"(case ins [find {ko} {ci('own')}])"
      wrapg=f"[#equalsData own {y}]" if anti!="doubleref" else f"[#equalsData {ref} [f0 {y}]]"
      own="[f1 own]"
    dl="[f0 [f1 purpose]]"; D="datum" if datum_=="let" else dl
    blets=(["datum "+dl] if datum_=="let" else [])
    if pre: blets.append(pre[0]+" "+pre[1])
    if pay=="mark": blets.append(f"funded [#lessThanEqualsInteger {A(own)}]"); paid=lambda o:f"[funded {A(o)}]"
    else:                                                             # let the lock's output, compare inside
      blets.append(f"lock {own}"); paid=lambda o:f"[#lessThanEqualsInteger {A('lock')} {A(o)}]"
    true=" true" if flag else ""
    wrap=lambda s:f"[#constrData zero [#mkCons {s} nil]]"
    sig=f"(case signers [find (\\ x x) [f0 {D}]{true}])"
    key=f"(case {paid('o')} red [f0 o])"
    wc=(lambda s:f"[f0 {s}]") if flag else (lambda s:f"[cred {s}]" if anti in("quadO","doubleO") else f"[f0 [f0 {s}]]")
    if self_=="inout":                                                # self-award as a filter on the output rows
      blets.append(f"me {wrap(sig)}"); key=f"(case [#equalsData [f0 [f0 o]] me] {key} red)"
    fields=f"(case fields [find (\\ o {key})] purpose)" if flag else f"(case fields (\\ win rest (case rest error [find (\\ o {key}) win])) purpose)"
    sel=f"(case (case tag (case ins (\\ _ #tailList)) [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 {D}]]]) {fields})"
    if self_=="final": body=f"(case [#equalsData {wc(sel)} {wrap(sig)}] unit)"
    elif self_=="insig":                                              # self-award as a filter on the signer rows
      blets.append(f"who {wc(sel)}")
      body=f"[(\\ _ unit) (case signers [find (\\ x (case [#equalsData who {wrap('x')}] x red)) [f0 {D}]{true}])]"
    else: body=f"[(\\ _ unit) [f0 {sel}]]"   # f0 makes a refund with a field fail; without it 10 quick diffs
    if wrapg: body=f"(case {wrapg} error {body})"
    red="(case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ zero ins (case [#dropList 7 ins] (\\ range signers BODY))))))"
    s="(\\ ctx (let ("+" ".join(lets)+") (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil "+red.replace("BODY","(let ("+" ".join(blets)+") "+body+")")+"))))))))"
    yield f"{anti}.{pay}.{self_}.{datum_}.{lov}",s
def rank():
  out=[]
  for n,s in plans():
    t=uplc.parse(s); p={}
    try: r=cost.score(t,prof=p)
    except uplc.Fail: r=None
    out.append((r["award"] if r else 10**6,n,r,p.get("equalsData",0),s))
  return sorted(out,key=lambda x:x[:2])
if __name__=="__main__":
  import check
  rs=rank(); N=int(next((a for a in sys.argv[1:] if a.isdigit()),12))
  print(len(rs),"plans;",sum(r[2] is None for r in rs),"fail a priced award")
  best={}
  for x in rs: best.setdefault(x[1].split(".")[0]+"/"+x[1].split(".")[2],x)
  for a,n,r,eq,s in rs[:N]: print(n,a,r and (r["bytes"],r["bits"],round(r["steps"]),a-44*r["bytes"]))
  print("--- best of each anti-join/self-award pair")
  for k,(a,n,r,eq,s) in best.items():
    if r is None: print(k,"FAILS"); continue
    t=uplc.parse(s); b=check.quick(t); print(f"{n:36} {a} {r['bytes']}B {r['bits']}b steps {r['steps']:.0f} exec {a-44*r['bytes']} eq {eq:.0f} quick {len(b)} {'EXACT' if check.exact(t) else 'HASH'}",flush=True)
    if "--write" in sys.argv: (HERE/(n+".src")).write_text(s+"\n")
