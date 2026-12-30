"""Toggle hand edits on b1 over all let orders. Exact lab cost."""
import sys, itertools
sys.path.insert(0, "lab")
import uplc, cost
from multiprocessing import Pool
def src(order, ff, lov, inl, miss, mark, letc, hd, ffw):
    H = "hd" if hd else "#headList"
    two = lambda e, s: f"[ff {e}]" if ff and s in ffw else f"[f0 [f0 {e}]]"
    L = (lambda e: f"[ada {e}]") if lov else (lambda e: f"[ada [#unValueData [f1 {e}]]]")
    eq = f"[#equalsData {two('[f1 h]','h')} {two('z','z')}]"
    M = f"(case (case c {eq} false) z)" if miss else f"(case c (case {eq} z) z)"
    d = dict(f0=f"(\\ x (case [#unConstrData x] (\\ _ {H})))", f1=f"(\\ x [{H} (case [#unConstrData x] (\\ _ #tailList))])", ff="(\\ x [f0 [f0 x]])", hd="#headList",
             ada="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if lov else "[#lookupCoin $ $]",
             find=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {M}) (case t [s s])] (case c [f1 h] v)))])")
    creator = two("[f1 purpose]", "c") if inl else "[f0 datum]"; dl = "[f1 [f0 [f1 purpose]]]" if inl else "[f1 datum]"
    low = "[ff [f0 range]]" if ff else "[f0 [f0 [f0 range]]]"
    lets = ("" if inl else "datum [f0 [f1 purpose]] ") + f"funded [#lessThanEqualsInteger {L('(case ins [find f0 [f0 purpose] false])')}]"
    body = f"""(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
      (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers (let ({lets})
      (case [(case tag [#equalsData {two('(case (case ins (\\ _ #tailList)) (case fields [find (\\ o (case [funded ' + L('o') + '] ' + mark + ' [f0 o]))]))','a')}]
        (\\ _ (case fields error [#lessThanEqualsInteger [#unIData {low}] [#unIData {dl}]])))
        (case signers [find (\\ x x) {creator} true])] unit))))))))))))))"""
    # group the last `letc` independent bindings where dependencies allow
    if letc:
        a, b = order[:-letc], order[-letc:]
        return "(\\ ctx (let (" + " ".join(f"{n} {d[n]}" for n in a) + ") (letc (" + " ".join(f"{n} {d[n]}" for n in b) + f") {body})))"
    return "(\\ ctx (let (" + " ".join(f"{n} {d[n]}" for n in order) + f") {body}))"
def job(o):
    s = src(*o)
    try: r = cost.score(uplc.parse(s))
    except (NameError, AssertionError, uplc.Fail): return None
    return r["bytes"] * 44 + r["mem"] * .0577 + r["cpu"] * .0000721, r["bits"], r["bytes"], r["steps"], o
if __name__ == "__main__":
    jobs = []
    for ff, lov, inl, miss, hd in itertools.product((0, 1), repeat=5):
        names = ["f0", "f1", "find", "ada"] + ["ff"] * ff + ["hd"] * hd
        ffws = [("h", "z", "a", "c"), ("h", "z", "c"), ("h", "z")] if ff else [()]
        orders = [o for o in itertools.permutations(names) if o.index("f0") < o.index("find") and o.index("f1") < o.index("find") and (not ff or o.index("f0") < o.index("ff") < o.index("find")) and (not hd or o[0] == "hd" or o[:2] == ("ada", "hd")) and (not lov or o.index("f1") < o.index("ada"))]
        jobs += [(o, ff, lov, inl, miss, "red" if inl else "datum", lc, hd, w) for o in orders for lc in (0, 2, 3) for w in ffws]
    with Pool(8) as p: rs = [r for r in p.imap_unordered(job, jobs, 8) if r]
    rs.sort(key=lambda r: r[0]); print(len(jobs), "tried", len(rs), "valid")
    seen = set()
    for r in rs:
        key = r[4][1:]
        if key in seen: continue
        seen.add(key); print(f"{r[0]:.1f} bits {r[1]} bytes {r[2]} steps {r[3]:.1f} ff,lov,inl,miss,mark,letc,hd,ffw={key}")
        if len(seen) > 14: break
    print("fewest bits:", min((r[1], round(r[0]), r[4]) for r in rs))
    open("candidates/hand/best.src", "w").write(src(*rs[0][4]))
