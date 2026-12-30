"""The one-lock variants on the two exact-credential bases (exact-red, and n1-object v12 with a shared lovelace reader)."""
import itertools, sys
import gen, cost, uplc
from gen import H, F01, EARLY, OUTS, Q, I, E, CH, T, REC, FO, IN, SG, loop
LOV = "lov (\\ x [#lookupCoin $ $ [#unValueData [f1 x]]])"; ADA = "ada [#lookupCoin $ $]"
def prog(find, own, sign, lov, leaf=False, extra="", order=None):
    """leaf: find returns the element itself (the input, the output, the signer)."""
    k = "(\\ o (case [funded [lov o]] red [f0 o]))" if lov else "(\\ o (case [funded [ada [#unValueData [f1 o]]]] red [f0 o]))"
    mine = f"[f1 {own}]" if leaf else own
    val = f"[lov {mine}]" if lov else f"[ada [#unValueData [f1 {mine}]]]"
    aw = leaf.replace("K", k) if leaf else f"[find {k}]"
    f0, f1 = F01.split(" f1 ")[0], "f1 " + F01.split(" f1 ")[1]
    defs = {"f0": f0, "f1": f1, "x": extra, "lov": LOV if lov else ADA, "find": "find " + find}
    o = order or (("f0", "f1", "lov", "x", "find") if lov else ("f0", "f1", "x", "find", "lov"))
    x = f"(case (case tag {OUTS} {EARLY}) (case fields {aw} purpose))"
    return f"""(\\ ctx (let ({' '.join(defs[n] for n in o)})
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ zero ins (case [#dropList 7 ins] (\\ range signers
 (let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger {val}])
  (case [#equalsData {'[f0 [f0 %s]]' % x if leaf else '[f0 %s]' % x} [#constrData zero [#mkCons {sign} nil]]] unit))))))))))))))))"""
two = "(case ins [find f0 [f0 purpose]])"
V = {
 "base": (loop("k v c", T % (f"[(\\ z (case c (case {E} z) z)) {REC}]", FO)), IN, SG, {}),
 "UNSAFE-nolock-flagged": (loop("k v c", T % (REC, FO)), IN, SG, {}),
 "UNSAFE-nolock": (loop("k v", T % (REC, "h")), two, "(case signers [find (\\ x x) [f0 datum]])", dict(leaf="(\\ win rest (case rest win [find K win]))")),
 "unit-scrutinee": (loop("k v c", T % (f"[(\\ z (case (case c {E} unit) z)) {REC}]", FO)), IN, SG, {}),
 "both-sides-key": (loop("q k v", T % ("[(\\ z (case [#equalsData [q h] [q z]] z)) (case t [s s])]", "h")), f"(case ins [find {Q} f0 [f0 purpose]])", f"(case signers [find {I} {I} [f0 datum]])", dict(leaf=f"(\\ win rest (case rest win [find {I} K win]))")),
 "handler-arg": (loop("m k v", T % (f"[m h {REC}]", "h")), f"(case ins [find (\\ h z (case [#equalsData {CH} [f0 [f0 [f1 z]]]] z)) f0 [f0 purpose]])", f"(case signers [find (\\ _ z z) {I} [f0 datum]])", dict(leaf="(\\ win rest (case rest win [find (\\ _ z z) K win]))")),
 "suffix-inline": (loop("k v c", T % (REC, f"(case c [(\\ z [(\\ g (case t [g g] z)) (\\ g h t (case {E} (case t [g g] z)))]) [f1 h]] v)")), IN, SG, {}),
}
V["first-of-credential-key"] = (loop("k v c", T % (REC, FO)), "(case ins [find (\\ i [f0 (case ins [first cred [cred i] false])]) [f0 purpose] false])", SG, None)
if __name__ == "__main__":
    for lov in (False, True):
        b = None
        for n, (f, own, sg, kw) in V.items():
            if kw is None: continue
            s = prog(f, own, sg, lov, **kw); name = f"exact{'-lov' if lov else ''}-{n}"
            name = name.replace(f"exact{'-lov' if lov else ''}-UNSAFE", f"UNSAFE-exact{'-lov' if lov else ''}")
            (H / f"{name}.src").write_text(s + "\n"); r = cost.score(uplc.parse(s)); b = b or r
            print(f"{name:36} {r['award']:6} ({r['award']-b['award']:+5})  {r['bytes']} bytes {r['bits']} bits ({r['bits']-b['bits']:+4})  {r['steps']:.1f} steps ({r['steps']-b['steps']:+.1f})")
    best = {}
    for lov in (False, True):
        for n in ("base", "unit-scrutinee"):
            for o in itertools.permutations(("f0", "f1", "lov", "find")):
                p = o + ("x",)
                if o.index("find") < max(o.index("f0"), o.index("f1")) or (lov and o.index("lov") < o.index("f1")): continue
                f, own, sg, kw = V[n]; r = cost.score(uplc.parse(prog(f, own, sg, lov, order=p))); best[(r["award"], r["bits"], lov, n, o)] = r["bytes"]
    print("orders:"); [print(" ", k, best[k]) for k in sorted(best)[:6]]
