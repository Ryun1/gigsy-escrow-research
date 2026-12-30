"""Exact price of every combination of machine-level rewrites of gigsy-217, over all legal let orders."""
import sys, itertools
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lab"))
import uplc, cost
def build(hd, tl, P, dat, e1, lov, order):
    H, T = ("hd" if hd else "#headList"), ("tl" if tl else "#tailList")
    d = {"hd": "#headList", "tl": "#tailList", "f0": f"(\\ x (case [#unConstrData x] (\\ _ {H})))", "f1": f"(\\ x [{H} (case [#unConstrData x] (\\ _ {T}))])",
         "P": "(\\ x [f0 [f0 x]])"}
    p = lambda on, x: f"[P {x}]" if P and on else f"[f0 [f0 {x}]]"
    eq = f"[#equalsData {p(1,'[f1 h]')} {p(1,'z')}]"
    nz = f"(case (case c {eq} false) z)" if e1 else f"(case c (case {eq} z) z)"
    d["find"] = f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {nz}) (case t [s s])] (case c [f1 h] v)))])"
    d["ada"] = "(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if lov else "[#lookupCoin $ $]"
    L = (lambda x: f"[ada {x}]") if lov else (lambda x: f"[ada [#unValueData [f1 {x}]]]")
    dt = "datum" if dat else "[f0 [f1 purpose]]"; poster = "[f0 datum]" if dat else p(1, "[f1 purpose]"); fill = "datum" if dat else "purpose"
    rng = "[P [f0 range]]" if P else "[f0 [f0 [f0 range]]]"
    b = " ".join(f"{n} {d[n]}" for n in order)
    return f"""(\\ ctx (let ({b}) (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers
 (let ({'datum [f0 [f1 purpose]]' if dat else ''} funded [#lessThanEqualsInteger {L('(case ins [find f0 [f0 purpose] false])')}])
  (case [#equalsData {p(1, f"(case (case tag (case ins (\\ _ {T})) [#lessThanEqualsInteger [#unIData {rng}] [#unIData [f1 {dt}]]]) (case fields [find (\\ o (case [funded {L('o')}] {fill} [f0 o]))] purpose))")}
     (case signers [find (\\ x x) {poster} true])] unit))))))))))))))))"""
def ok(order, hd, tl, P, lov):
    at = {n: i for i, n in enumerate(order)}; dep = [("f0", "find"), ("f1", "find")]
    if hd: dep += [("hd", "f0"), ("hd", "f1")]
    if tl: dep += [("tl", "f1")]
    if P: dep += [("f0", "P"), ("P", "find")]
    if lov: dep += [("f1", "ada")]
    return all(at[a] < at[b] for a, b in dep)
if __name__ == "__main__":
    out = []
    for hd, tl, P, dat, e1, lov in itertools.product((0, 1), repeat=6):
        names = [n for n, on in (("hd", hd), ("tl", tl), ("f0", 1), ("f1", 1), ("P", P), ("find", 1), ("ada", 1)) if on]; best = None
        for o in itertools.permutations(names):
            if not ok(o, hd, tl, P, lov): continue
            t = uplc.parse(build(hd, tl, P, dat, e1, lov, o)); b = uplc.bits(t)
            if best is None or b < best[0]: best = (b, o, t)
        s = cost.score(best[2]); out.append((s["award"], s["bits"], round(s["steps"], 1), dict(hd=hd, tl=tl, P=P, dat=dat, e1=e1, lov=lov), best[1]))
    for r in sorted(out, key=lambda r: r[0])[:14]: print(*r)
