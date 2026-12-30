"""Exact base (whole credential compared). Accessor and layout choices, exact lab cost, all let orders."""
import sys, itertools
sys.path.insert(0,"lab"); import uplc, cost
from multiprocessing import Pool
B=chr(92); n1=lambda f:(lambda e:f"[{f} {e}]"); f0,f1=n1("f0"),n1("f1")
OPT=dict(ff=(0,1), g=(0,1), dt=(0,1), hd=(0,1), lov=(0,1,2), dl=(0,1,2), miss=(0,1,2), ctxo=(0,1), fund=(0,1), via=(0,1), refp=("purpose","range"), ck=(0,1,2,3,4), adain=(0,1), sigc=("true","nil"))
def build(o,order):
    H="hd" if o["hd"] else "#headList"
    two=n1("ff") if o["ff"] else (lambda e:f0(f0(e)))
    dt=n1("dt") if o["dt"] else (lambda e:f0(f1(e)))
    G=n1("g") if o["g"] else (lambda e:two(f1(e)) if not o["dt"] else f0(dt(e)))
    A={0:lambda e:f"[ada [#unValueData {f1(e)}]]",1:lambda e:f"[ada {e}]",2:lambda e:f"[ada {f1(e)}]"}[o["lov"]]
    EQ=f"[#equalsData {G('h')} {two('z')}]"
    M=f"(case (case c {EQ} {'false' if o['miss']==1 else 'unit'}) z)" if o["miss"] else f"(case c (case {EQ} z) z)"
    at=f"(case [#unConstrData x] ({B} _ p))"
    d=dict(at=f"({B} p x {at})",hd="#headList",f0=f"[at {H}]" if o["via"] else f"({B} x (case [#unConstrData x] ({B} _ {H})))",
      f1=f"[at ({B} l (case l ({B} _ {H})))]" if o["via"] else f"({B} x [{H} (case [#unConstrData x] ({B} _ #tailList))])",
      ff=f"({B} x {f0(f0('x'))})",dt=f"({B} x {f0(f1('x'))})",g=f"({B} x {f0(dt('x')) if o['dt'] else two(f1('x'))})",
      ada={0:"[#lookupCoin $ $]",1:f"({B} o [#lookupCoin $ $ [#unValueData [f1 o]]])",2:f"({B} o [#lookupCoin $ $ [#unValueData o]])"}[o["lov"]],
      find=f"({B} k v c raw _ [({B} w (case [#unListData raw] [w w])) ({B} s h t (case [#equalsData [k h] v] [({B} z {M}) (case t [s s])] (case c [f1 h] v)))])")
    D={0:dt("purpose"),1:"datum",2:"datum"}[o["dl"]]; key={0:G("purpose"),1:"[f0 datum]",2:"key"}[o["dl"]]
    OWN="(case ins [find f0 [f0 purpose] false])"
    K=f"({B} o (case [{'funded' if o['fund'] else '#lessThanEqualsInteger lk'} {A('o')}] {'datum' if o['ck']==4 and o['dl'] else 'red'} [f0 o]))"
    late=f"[#lessThanEqualsInteger [#unIData {two('[f0 range]')}] [#unIData [f1 {D}]]]"
    P=f"(case (case tag (case ins ({B} _ #tailList)) {late}) (case fields [find {K}] {o['refp']}))"
    S=f"(case signers [find ({B} x x) {key} {o['sigc']}])"
    if o["ck"]==0: fin=f"(case [#equalsData {f0(P)} [#constrData zero [#mkCons {S} nil]]] unit)"
    elif o["ck"]==1: fin=f"(case [#equalsData (case (case [#unConstrData {f0(P)}] #dropList) ({B} a _ a) red) {S}] unit)"
    elif o["ck"]==2: fin=f"(case [#unConstrData {f0(P)}] ({B} u l (case [#equalsData {S} [#headList l]] unit (case u error unit))))"
    elif o["ck"]==4: fin=f"(case [#equalsData (case [#unConstrData {f0(P)}] ({B} t (case t {H} #listData))) {S}] unit)"
    else: fin=f"(case [#equalsData [#constrData zero [#mkCons {S} nil]] {f0(P)}] unit)"
    lets=("datum "+dt("purpose")+" " if o["dl"] else "")+("key [f0 datum] " if o["dl"]==2 else "")+(f"funded [#lessThanEqualsInteger {A(OWN)}]" if o["fund"] else f"lk {A(OWN)}")
    if o["adain"]: lets=f"ada {d['ada']} "+lets
    b=f"(let ({lets}) {fin})"
    b=f"(case [#unConstrData {'[f0 ctx]' if o['ctxo'] else 'tx'}] ({B} zero ins (case [#dropList 7 ins] ({B} range signers {b}))))"
    b=f"(case [#unConstrData red] ({B} tag fields {b}))"
    if o["ctxo"]: b=f"(case (case [#unConstrData ctx] ({B} _ #tailList)) ({B} red more (case more ({B} purpose nil {b}))))"
    else: b=f"(case (case [#unConstrData ctx] #dropList) ({B} tx rem (case rem ({B} red more (case more ({B} purpose nil {b}))))))"
    return f"({B} ctx (let ({' '.join(f'{n} {d[n]}' for n in order)}) {b}))"
def orders(o):
    deps=dict(f0={"hd"}|{"at"},f1={"hd","at"},ff={"f0"},dt={"f0","f1"},g={"f0","f1","ff","dt"},find={"f0","f1","ff","g","dt"},ada={"f1"} if o["lov"]==1 else set(),hd=set(),at=set())
    ns=[n for n,k in(("at","via"),("hd","hd")) if o[k]]+["f0","f1"]+[n for n in("dt","ff","g") if o[n]]+["find"]+([] if o["adain"] else ["ada"])
    def go(done,left):
        if not left: yield tuple(done); return
        for n in left:
            if not (deps[n]&set(left)): yield from go(done+[n],[m for m in left if m!=n])
    return go([],ns)
def job(a):
    o,order=a; s=build(o,order)
    try: r=cost.score(uplc.parse(s))
    except (uplc.Fail,NameError,AssertionError): return None
    ex=r["mem"]*.0577+r["cpu"]*.0000721
    return r["award"], r["bits"]*5.5+ex, r["bits"], r["bytes"], round(r["steps"],1), {k:v for k,v in o.items() if v not in(0,"purpose","true")}, order, s
def main(maxon=3,nproc=2):
    J=[]
    for vs in itertools.product(*OPT.values()):
        o=dict(zip(OPT,vs))
        if sum(bool(o[k]) for k in("ff","g","dt","hd","via","ctxo","miss"))+(not o["fund"])+(o["refp"]!="purpose")+(o["ck"]>0)+(o["sigc"]!="true")+o["adain"]>maxon: continue
        if o["refp"]!="purpose" and maxon<9 and sum(bool(o[k]) for k in("ff","g","dt","hd","via"))>0: continue
        J+=[(o,p) for p in orders(o)]
    print(len(J),"jobs",flush=True)
    with Pool(nproc) as p: R=[r for r in p.imap_unordered(job,J,64) if r]
    print(len(R),"valid")
    for k,name in((0,"award"),(1,"smooth"),(2,"bits")):
        R.sort(key=lambda r:(r[k],r[1])); seen=set(); print("by",name)
        for r in R:
            q=str(r[5])
            if q in seen: continue
            seen.add(q); print(f"  {r[0]} smooth {r[1]:.1f}",*r[2:7])
            if len(seen)>11: break
        open(f"candidates/r2-access/exact/{name}.src","w").write(R[0][7])
if __name__=="__main__": main(int(sys.argv[1]))
