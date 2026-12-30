"""What find returns (output, input, or the element itself) x composed accessors (ff, g=f0.f0.f1, fff). Exact lab cost, all let orders."""
import sys, itertools
sys.path.insert(0,"lab"); sys.path.insert(0,"candidates/r2-access")
import uplc, cost
from multiprocessing import Pool
B=chr(92)
OPT=dict(ri=("f1h","h"), ro=("v","h"), ff=(0,1), g=(0,1), fff=(0,1), f01=(0,1), lov=(0,1,2), dl=(0,1), miss=(0,1), ctxo=(0,1), fund=(0,1))
def build(o,order):
    n1=lambda f:(lambda e:f"[{f} {e}]")
    f0,f1=n1("f0"),n1("f1")
    two=n1("ff") if o["ff"] else (lambda e:f0(f0(e)))
    three=n1("fff") if o["fff"] else (lambda e:two(f0(e)))
    dt=n1("dt") if o["f01"] else (lambda e:f0(f1(e)))         # f0.f1
    G=n1("g") if o["g"] else (lambda e:two(f1(e)) if not o["f01"] else f0(dt(e)))
    A={0:lambda e:f"[ada [#unValueData {f1(e)}]]",1:lambda e:f"[ada {e}]",2:lambda e:f"[ada {f1(e)}]"}[o["lov"]]
    z=G("z") if o["ri"]=="h" else two("z")
    EQ=f"[#equalsData {G('h')} {z}]"
    M=f"(case (case c {EQ} false) z)" if o["miss"] else f"(case c (case {EQ} z) z)"
    RI=f1("h") if o["ri"]=="f1h" else "h"; ret="h" if RI==o["ro"] else f"(case c {RI} {o['ro']})"
    d=dict(f0=f"({B} x (case [#unConstrData x] ({B} _ #headList)))", f1=f"({B} x [#headList (case [#unConstrData x] ({B} _ #tailList))])",
      ff=f"({B} x {f0(f0('x'))})", fff=f"({B} x {f0(two('x'))})", dt=f"({B} x {f0(f1('x'))})",
      g=f"({B} x {f0(dt('x')) if o['f01'] else two(f1('x'))})",
      ada={0:"[#lookupCoin $ $]",1:f"({B} o [#lookupCoin $ $ [#unValueData [f1 o]]])",2:f"({B} o [#lookupCoin $ $ [#unValueData o]])"}[o["lov"]],
      find=f"({B} k v c raw _ [({B} w (case [#unListData raw] [w w])) ({B} s h t (case [#equalsData [k h] v] [({B} z {M}) (case t [s s])] {ret}))])")
    D="datum" if o["dl"] else dt("purpose"); key=f0("datum") if o["dl"] else G("purpose"); mark="datum" if o["dl"] else "red"
    OWN="(case ins [find f0 [f0 purpose] false])"; OWN=f1(OWN) if o["ri"]=="h" else OWN
    fp="funded" if o["fund"] else "own"
    K=f"({B} o (case [funded {A('o')}] {mark} [f0 o]))" if o["fund"] else f"({B} o (case [#lessThanEqualsInteger lk {A('o')}] {mark} [f0 o]))"
    late=f"[#lessThanEqualsInteger [#unIData {three('range')}] [#unIData [f1 {D}]]]"
    P=f"(case (case tag (case ins ({B} _ #tailList)) {late}) (case fields [find {K}] {'range' if o['ro']=='h' else 'purpose'}))"
    H=three(P) if o["ro"]=="h" else two(P)
    b=f"(case [#equalsData {H} (case signers [find ({B} x x) {key} true])] unit)"
    lets=("datum [f0 [f1 purpose]] " if o["dl"] else "")+(f"funded [#lessThanEqualsInteger {A(OWN)}]" if o["fund"] else f"lk {A(OWN)}")
    b=f"(let ({lets}) {b})"
    b=f"(case [#unConstrData {'[f0 ctx]' if o['ctxo'] else 'tx'}] ({B} _ ins (case [#dropList 7 ins] ({B} range signers {b}))))"
    b=f"(case [#unConstrData red] ({B} tag fields {b}))"
    if o["ctxo"]: b=f"(case (case [#unConstrData ctx] ({B} _ #tailList)) ({B} red more (case more ({B} purpose nil {b}))))"
    else: b=f"(case (case [#unConstrData ctx] #dropList) ({B} tx rem (case rem ({B} red more (case more ({B} purpose nil {b}))))))"
    return f"({B} ctx (let ({' '.join(f'{n} {d[n]}' for n in order)}) {b}))"
def names(o): return ["f0","f1"]+[n for n,k in(("dt","f01"),("ff","ff"),("g","g"),("fff","fff")) if o[k]]+["ada","find"]
def job(a):
    o,order=a; s=build(o,order)
    try: r=cost.score(uplc.parse(s))
    except (uplc.Fail,NameError,AssertionError): return None
    ex=r["mem"]*.0577+r["cpu"]*.0000721
    return r["bytes"]*44+ex, r["bits"]*5.5+ex, r["bits"], r["bytes"], round(r["steps"],1), {k:v for k,v in o.items() if v}, order, s
def orders(ns):
    # helpers in dependency order; ada and find float (scope errors are rejected by NameError)
    core=[n for n in ns if n not in("ada","find")]
    for i in range(len(core)+1):
        w=core[:i]+["ada"]+core[i:]
        yield tuple(w+["find"])
        if i==len(core): yield tuple(core+["find","ada"])
if __name__=="__main__":
    J=[]
    for vs in itertools.product(*OPT.values()):
        o=dict(zip(OPT,vs))
        for p in orders(names(o)): J.append((o,p))
        if not o["f01"]: J+= [(o,tuple(["f1","f0"]+list(p[2:]))) for p in orders(names(o)) if p[:2]==("f0","f1")]
    print(len(J),"jobs",flush=True)
    with Pool(2) as p: R=[r for r in p.imap_unordered(job,J,64) if r]
    print(len(R),"valid")
    for key,name in((0,"award"),(1,"smooth"),(2,"bits")):
        R.sort(key=lambda r:r[key]); seen=set(); print("by",name)
        for r in R:
            k=str(r[5])
            if k in seen: continue
            seen.add(k); print(f"  {r[0]:.1f} smooth {r[1]:.1f}",*r[2:7])
            if len(seen)>11: break
        open(f"candidates/r2-access/g2-{name}.src","w").write(R[0][7])
