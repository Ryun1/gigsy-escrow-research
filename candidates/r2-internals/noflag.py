"""find without a flag: the unwinding check compares [c h] with [c z]. For signers and outputs c is the identity, which can never clash
(a mismatched element differs from the matched one), so only inputs do the only-one-lock check. A match returns the element itself."""
import sys, itertools
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lab"))
import uplc, cost
def build(P, idb, dat, order, rest="error"):
    d = {"f0": "(\\ x (case [#unConstrData x] (\\ _ #headList)))", "f1": "(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])", "P": "(\\ x [f0 [f0 x]])", "id": "(\\ x x)",
         "ada": "[#lookupCoin $ $]", "find": "(\\ c k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case [#equalsData [c h] [c z]] z)) (case t [s s])] h))])"}
    p = lambda x: f"[P {x}]" if P else f"[f0 [f0 {x}]]"
    I = "id" if idb else "(\\ x x)"; dt = "datum" if dat else "[f0 [f1 purpose]]"; poster = "[f0 datum]" if dat else p("[f1 purpose]"); fill = "datum" if dat else "purpose"
    b = " ".join(f"{n} {d[n]}" for n in order)
    return f"""(\\ ctx (let ({b}) (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers
 (let ({'datum [f0 [f1 purpose]]' if dat else ''} funded [#lessThanEqualsInteger [ada [#unValueData [f1 [f1 (case ins [find (\\ i {p('[f1 i]')}) f0 [f0 purpose]])]]]]])
  (case [#equalsData {p(f"[f0 (case (case tag (case ins (\\ _ #tailList)) [#lessThanEqualsInteger [#unIData {p('[f0 range]')}] [#unIData [f1 {dt}]]]) (case fields (\\ win rest (case rest {rest} [find {I} (\\ o (case [funded [ada [#unValueData [f1 o]]]] {fill} [f0 o])) win])) range))]")}
     (case signers [find {I} {I} {poster}])] unit))))))))))))))))"""
for P, idb, dat in itertools.product((0, 1), repeat=3):
    best = None; names = ["f0", "f1", "find", "ada"] + ["P"] * P + ["id"] * idb
    for o in itertools.permutations(names):
        if P and o.index("P") < o.index("f0"): continue
        t = uplc.parse(build(P, idb, dat, o)); b = uplc.bits(t)
        if best is None or b < best[0]: best = (b, o, t)
    try: s = cost.score(best[2]); print(s["award"], s["bits"], round(s["steps"], 1), dict(P=P, idb=idb, dat=dat), best[1])
    except uplc.Fail: print("fails", P, idb, dat)
open(Path(__file__).parent / "noflag.src", "w").write(build(0, 0, 1, ["f0", "f1", "find", "ada"]))
