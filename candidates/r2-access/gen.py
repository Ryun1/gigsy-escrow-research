"""Parametrised plumbing generator around gigsy-217. Exact lab cost for every combination and let order."""
import sys, itertools
sys.path.insert(0,"lab")
import uplc, cost
from multiprocessing import Pool
B=chr(92)
OPT=dict(ctxo=("std","f0ctx","f01ctx"), own=(0,1,2), refp=("purpose","own","range"), kf=(0,1), sigc=("true","nil"), ff=(0,1), lov=(0,1), miss=(0,1), dl=(0,1,2), f1v=(0,1), hd=(0,1),
         adapos=(0,1,2), findpos=(0,1))
def build(o,order):
    H="hd" if o["hd"] else "#headList"
    two=(lambda e:f"[ff {e}]") if o["ff"] else (lambda e:f"[f0 [f0 {e}]]")
    L=(lambda e:f"[ada {e}]") if o["lov"] else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    EQ=f"[#equalsData {two('[f1 h]')} {two('z')}]"
    M=f"(case (case c {EQ} false) z)" if o["miss"] else f"(case c (case {EQ} z) z)"
    d=dict(hd="#headList", f0=f"({B} x (case [#unConstrData x] ({B} _ {H})))",
      f1=f"({B} x [{H} (case [#unConstrData x] ({B} _ #tailList))])" if not o["f1v"] else f"({B} x (case [#unConstrData x] ({B} _ l (case l ({B} _ {H})))))",
      ff=f"({B} x [f0 [f0 x]])", ada=f"({B} o [#lookupCoin $ $ [#unValueData [f1 o]]])" if o["lov"] else "[#lookupCoin $ $]",
      find=f"({B} k v c raw _ [({B} w (case [#unListData raw] [w w])) ({B} s h t (case [#equalsData [k h] v] [({B} z {M}) (case t [s s])] (case c [f1 h] v)))])")
    # dl 0: inline datum; 1: let datum; 2: let some = f1 purpose
    D={0:"[f0 [f1 purpose]]",1:"datum",2:"[f0 some]"}[o["dl"]]
    key=f"[f0 {D}]" if o["dl"]==1 else two("[f1 purpose]" if o["dl"]==0 else "some")
    mark="datum" if o["dl"]==1 else "red" if o["ctxo"]!="f01ctx" else "purpose"
    if o["ctxo"]=="f01ctx" and mark=="purpose": mark="range"
    OWN="(case ins [find f0 [f0 purpose] false])"
    pred=f"[funded {L('o')}]" if o["own"]==0 else f"[#lessThanEqualsInteger {L('own')} {L('o')}]"
    if o["own"]==2: pred=f"[#lessThanEqualsInteger lk {L('o')}]"
    K=f"({B} o (case {pred} {mark} [f0 o]))" if not o["kf"] else f"({B} o [f0 (case {pred} {mark} o)])"
    if o["kf"] and mark=="red": return None  # f0 of the redeemer can equal the winner
    late=f"[#lessThanEqualsInteger [#unIData {two('[f0 range]')}] [#unIData [f1 {D}]]]"
    red="[f1 ctx]" if o["ctxo"]=="f01ctx" else "red"; tx="tx" if o["ctxo"]=="std" else "[f0 ctx]"
    b=f"""(case [#equalsData {two(f"(case (case tag (case ins ({B} _ #tailList)) {late}) (case fields [find {K}] {o['refp']}))")} (case signers [find ({B} x x) {key} {o['sigc']}])] unit)"""
    ls=[]
    if o["dl"]==1: ls.append(("datum","[f0 [f1 purpose]]"))
    if o["dl"]==2: ls.append(("some","[f1 purpose]"))
    ls.append([("funded",f"[#lessThanEqualsInteger {L(OWN)}]"),("own",OWN),("lk",L(OWN))][o["own"]])
    if o["adapos"]==2: ls.insert(0,("ada",d["ada"]))
    b="(let ("+" ".join(f"{n} {e}" for n,e in ls)+f") {b})"
    b=f"(case [#dropList 7 ins] ({B} range signers {b}))"
    b=f"(case [#unConstrData {tx}] ({B} _ ins {b}))"
    b=f"(case [#unConstrData {red}] ({B} tag fields {b}))"
    s=(f"ada {d['ada']} " if o["adapos"]==1 else "")+(f"find {d['find']} " if o["findpos"] else "")
    if s: b=f"(let ({s}) {b})"
    if o["ctxo"]=="std": b=f"(case (case [#unConstrData ctx] #dropList) ({B} tx rem (case rem ({B} red more (case more ({B} purpose nil {b}))))))"
    elif o["ctxo"]=="f0ctx": b=f"(case (case [#unConstrData ctx] ({B} _ #tailList)) ({B} red more (case more ({B} purpose nil {b}))))"
    else: b=f"(case (case [#unConstrData ctx] ({B} _ [#dropList 2])) ({B} purpose nil {b}))"
    return f"({B} ctx (let ({' '.join(f'{n} {d[n]}' for n in order)}) {b}))"
def job(a):
    o,order=a; s=build(o,order)
    if not s: return None
    try: r=cost.score(uplc.parse(s))
    except (uplc.Fail,NameError,AssertionError): return None
    return r["bytes"]*44+r["mem"]*.0577+r["cpu"]*.0000721, r["bits"]*5.5+r["mem"]*.0577+r["cpu"]*.0000721, r["bits"], r["bytes"], round(r["steps"],1), {k:v for k,v in o.items() if v not in(0,"std","true","purpose")}, order, s
def jobs():
    for vs in itertools.product(*OPT.values()):
        o=dict(zip(OPT,vs))
        if o["refp"]=="own" and o["own"]!=1: continue
        if o["ff"]+o["lov"]+o["miss"]+o["f1v"]+o["hd"]+o["kf"]>2: continue
        names=(["hd"] if o["hd"] else [])+["f0","f1"]+(["ff"] if o["ff"] else [])+(["ada"] if o["adapos"]==0 else [])+([] if o["findpos"] else ["find"])
        if o["findpos"] and o["adapos"]==0: pass
        for p in itertools.permutations(names):
            ix=p.index
            if o["hd"] and ix("hd")>min(ix("f0"),ix("f1")): continue
            if o["ff"] and ix("ff")<ix("f0"): continue
            if "find" in p and (ix("find")<max(ix("f0"),ix("f1")) or o["ff"] and ix("find")<ix("ff")): continue
            if o["lov"] and "ada" in p and ix("ada")<ix("f1"): continue
            yield o,p
if __name__=="__main__":
    J=list(jobs()); print(len(J),"jobs",flush=True)
    with Pool(2) as p: R=[r for r in p.imap_unordered(job,J,64) if r]
    print(len(R),"valid")
    for key,name in((0,"award"),(1,"smooth")):
        R.sort(key=lambda r:r[key]); seen=set(); print("by",name)
        for r in R:
            k=str({a:b for a,b in r[5].items() if a not in("adapos","findpos")})
            if k in seen: continue
            seen.add(k); print(f"  {r[0]:.1f} smooth {r[1]:.1f}",*r[2:7])
            if len(seen)>13: break
        open(f"candidates/r2-access/best-{name}.src","w").write(R[0][7])
