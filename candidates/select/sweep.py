"""Sweep of equivalent small choices around s1.src (the refund time check selects the searched value)."""
import sys, itertools
sys.path.insert(0, "lab")
import uplc, cost
from multiprocessing import Pool
OPT = dict(ff=(0, 1), lov=(0, 1), miss=(0, 1), dl=(0, 1), hd=(0, 1), mark=("datum", "red"), adapos=(0, 1, 2, 3, 4, 5, 6), findpos=(0, 1, 2, 3, 4, 5), letc=(0, 2))
def build(o, order):
    hd = "hd" if o["hd"] else "#headList"
    two = (lambda e: f"[ff {e}]") if o["ff"] else (lambda e: f"[f0 [f0 {e}]]")
    L = (lambda e: f"[ada {e}]") if o["lov"] else (lambda e: f"[ada [#unValueData [f1 {e}]]]")
    EQ = f"[#equalsData {two('[f1 h]')} {two('z')}]"
    M = f"(case (case c {EQ} false) z)" if o["miss"] else f"(case c (case {EQ} z) z)"
    d = dict(hd="#headList", f0=f"(\\ x (case [#unConstrData x] (\\ _ {hd})))", f1=f"(\\ x [{hd} (case [#unConstrData x] (\\ _ #tailList))])", ff="(\\ x [f0 [f0 x]])",
             ada="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if o["lov"] else "[#lookupCoin $ $]",
             find=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {M}) (case t [s s])] (case c [f1 h] v)))])")
    datum = "datum" if o["dl"] else "[f0 [f1 purpose]]"
    creator = "[f0 datum]" if o["dl"] else two("[f1 purpose]")
    def at(i, b, extra=""):
        s = ("ada " + d["ada"] + " " if o["adapos"] == i else "") + (f"find {d['find']} " if o["findpos"] == i else "") + extra
        return f"(let ({s}) {b})" if s else b
    X = f"[#lessThanEqualsInteger [#unIData {two('[f0 range]')}] [#unIData [f1 {datum}]]]"
    b = f"""(case [#equalsData {two(f"(case (case tag (case ins (" + chr(92) + f" _ #tailList)) {X}) (case fields [find (" + chr(92) + f" o (case [funded {L('o')}] {o['mark']} [f0 o]))] purpose))")} (case signers [find (\\ x x) {creator} true])] unit)"""
    b = at(6, b, f"funded [#lessThanEqualsInteger {L('(case ins [find f0 [f0 purpose] false])')}]")
    if o["dl"]: b = f"(let (datum [f0 [f1 purpose]]) {b})"
    b = at(5, b); b = f"(case [#dropList 7 ins] (\\ range signers {b}))"
    b = at(4, b); b = f"(case [#unConstrData tx] (\\ _ ins {b}))"
    b = at(3, b); b = f"(case [#unConstrData red] (\\ tag fields {b}))"
    b = at(2, b); b = f"(case more (\\ purpose nil {b}))"
    b = at(1, b); b = f"(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more {b}))))"
    if o["letc"]:
        a, q = order[:-o["letc"]], order[-o["letc"]:]
        return f"(\\ ctx (let ({' '.join(f'{n} {d[n]}' for n in a)}) (letc ({' '.join(f'{n} {d[n]}' for n in q)}) {b})))"
    return f"(\\ ctx (let ({' '.join(f'{n} {d[n]}' for n in order)}) {b}))"
def job(a):
    o, order = a; s = build(o, order)
    try: r = cost.score(uplc.parse(s))
    except (uplc.Fail, NameError, AssertionError): return None
    return r["bytes"] * 44 + r["mem"] * .0577 + r["cpu"] * .0000721, r["bits"], r["bytes"], round(r["steps"], 1), {k: v for k, v in o.items() if v}, order, s
if __name__ == "__main__":
    J = []
    for vs in itertools.product(*OPT.values()):
        o = dict(zip(OPT, vs))
        if not o["dl"] and o["mark"] == "datum": continue
        names = (["hd"] if o["hd"] else []) + ["f0", "f1"] + (["ff"] if o["ff"] else []) + (["ada"] if o["adapos"] == 0 else []) + (["find"] if o["findpos"] == 0 else [])
        if o["adapos"] and o["findpos"] and o["letc"]: continue
        for p in itertools.permutations(names):
            ix = p.index
            if o["hd"] and p[0] != "hd" and p[:2] != ("ada", "hd"): continue
            if o["ff"] and ix("ff") < ix("f0"): continue
            if "find" in p and (ix("find") < max(ix("f0"), ix("f1")) or o["ff"] and ix("find") < ix("ff")): continue
            if o["lov"] and "ada" in p and ix("ada") < ix("f1"): continue
            J.append((o, p))
    with Pool(6) as p: R = [r for r in p.imap_unordered(job, J, 32) if r]
    R.sort(key=lambda r: r[0]); print(len(J), "tried", len(R), "valid"); seen = set()
    for r in R:
        k = (r[3], str({a: b for a, b in r[4].items() if a not in ("adapos", "findpos")}))
        if k in seen: continue
        seen.add(k); print(f"{r[0]:.1f}", *r[1:6])
        if len(seen) > 11: break
    open("candidates/select/best.src", "w").write(R[0][6])
