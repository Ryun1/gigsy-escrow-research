"""Sweep of small equivalent choices around the 'find opens its own argument' design (n1.src)."""
import sys, itertools
sys.path.insert(0, "lab")
import uplc, cost
from multiprocessing import Pool
OPT = dict(ff=(0, 1), cred=(0, 1), lov=(0, 1), miss=(0, 1), dl=(0, 1), hd=(0, 1), mark=("datum", "red"), g01=(0, 1), adapos=(0, 1, 2, 3, 4, 5, 6))
DEP = dict(hd="", f0="hd", f1="hd", ff="f0", cred="ff f0 f1", ada="f1")
def build(o, order):
    hd = "hd" if o["hd"] else "#headList"
    two = (lambda e: f"[ff {e}]") if o["ff"] else (lambda e: f"[f0 [f0 {e}]]")
    cr = (lambda e: f"[cred {e}]") if o["cred"] else (lambda e: two(f"[f1 {e}]"))
    L = (lambda e: f"[ada {e}]") if o["lov"] else (lambda e: f"[ada [#unValueData [f1 {e}]]]")
    d = dict(hd="#headList", f0=f"(\\ x (case [#unConstrData x] (\\ _ {hd})))", f1=f"(\\ x [{hd} (case [#unConstrData x] (\\ _ #tailList))])",
             ff="(\\ x [f0 [f0 x]])", cred=f"(\\ i {two('[f1 i]')})", ada="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if o["lov"] else "[#lookupCoin $ $]")
    EQ = f"[#equalsData {cr('h')} {cr('z')}]"
    M = f"(case (case c false {EQ}) z)" if o["miss"] else f"(case c z (case {EQ} z))"
    datum = "datum" if o["dl"] else "[f0 [f1 purpose]]"
    find = f"""(\\ k x raw _ (case [#unConstrData x] (\\ c vl (case vl
      (\\ v r [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {M}) (case t [s s])] (case r (\\ _ _ h) (case c [#equalsData {two('v')}]))))])
      (case c error (\\ _ [#lessThanEqualsInteger [#unIData {two('[f0 range]')}] [#unIData [f1 {datum}]]]))))))"""
    a = ("ada", d["ada"]); slot = lambda i: f"{a[0]} {a[1]} " if o["adapos"] == i else ""
    w = lambda i, b: f"(let ({slot(i)}) {b})" if o["adapos"] == i else b
    tops = " ".join(f"{n} {d[n]}" for n in order if n != "ada" or o["adapos"] == 0)
    lets = slot(4) + (f"datum [f0 [f1 purpose]] " if o["dl"] else "") + slot(5) + f"find {find} " + slot(6) + f"funded [#lessThanEqualsInteger {L('[f1 (case ins [find f0 purpose])]')}]"
    end = f"""(case [(case (case ins (\\ _ #tailList)) [find (\\ o (case [funded {L('o')}] {o['mark']} [f0 o])) red]) (case signers [find (\\ x x) {datum}])] unit)"""
    b = f"(let ({lets}) {end})"
    b = f"(case [#dropList 7 ins] (\\ range signers {b}))"
    b = w(3, b); b = f"(case [#unConstrData tx] (\\ _ ins {b}))"
    b = w(2, b); b = f"(case more (\\ purpose nil {b}))"
    b = w(1, b); b = f"(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more {b}))))"
    return f"(\\ ctx (let ({tops}) {b}))"
def job(a):
    o, order = a; s = build(o, order)
    try: r = cost.score(uplc.parse(s))
    except (uplc.Fail, NameError, AssertionError): return None
    return r["bytes"] * 44 + r["mem"] * .0577 + r["cpu"] * .0000721, r["bits"], r["bytes"], round(r["steps"], 1), {k: v for k, v in o.items() if v}, order, s
if __name__ == "__main__":
    J = []
    for vs in itertools.product(*OPT.values()):
        o = dict(zip(OPT, vs))
        if o["g01"] or (not o["dl"] and o["mark"] == "datum"): continue
        names = [n for n in ("hd", "f0", "f1", "ff", "cred", "ada") if n in ("f0", "f1") or (n == "ada" and o["adapos"] == 0) or (n not in ("ada",) and o.get(n))]
        for order in itertools.permutations(names):
            if any(x in names and order.index(x) > order.index(n) for n in names for x in DEP[n].split() if not (n == "ada" and not o["lov"])): continue
            J.append((o, order))
    with Pool(8) as p: R = [r for r in p.imap_unordered(job, J, 16) if r]
    R.sort(key=lambda r: r[0]); print(len(J), "tried", len(R), "valid"); seen = set()
    for r in R:
        k = (r[3], str({a: b for a, b in r[4].items() if a != "adapos"}))
        if k in seen: continue
        seen.add(k); print(f"{r[0]:.1f}", *r[1:6])
        if len(seen) > 14: break
    open("candidates/opener/best.src", "w").write(R[0][6])
