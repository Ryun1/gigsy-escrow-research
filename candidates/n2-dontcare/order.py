"""order.py: ramosn's skeleton (candidates/public/ramosn-221.src) with every legal order of its bindings; bytestring padding differs. Prints the cheapest."""
from valid import *
import uplc, itertools
U = "(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
CR = "[u (\\ a _ (case [#unConstrData a] (\\ g (case g #headList #listData))))]"
FIND = "(\\ K v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [K (\\ a b (case [#equalsData a v] (case b (case c (\\ p _ t [(\\ z (case [#equalsData [cr p] [cr z]] z)) (case t [s s])]) [s s])) (\\ _ (case c [#headList b] v))))])])"
VAR = {"cr": 1}
LOVS = ["(\\ r [#lookupCoin $ $ [#unValueData [#headList r]]])", "[#lookupCoin $ $]"]
def items(style):
    lov = LOVS[style]; own = "[u (\\ _ lov) [find u own false ins]]" if style == 0 else "[lov [#unValueData [u (\\ _ #headList) [find u own false ins]]]]"
    return {
     "u": (set(), lambda b: f"(let (u {U}) {b})"), "lov": (set(), lambda b: f"(let (lov {lov}) {b})"),
     "cr": ({"u"}, lambda b: f"(let (cr {CR}) {b})"), "find": ({"cr"}, lambda b: f"(let (find {FIND}) {b})"),
     "ctx": ({"u"}, lambda b: f"[u [u (\\ ins txr ctxr {b})]]"), "more": ({"ctx"}, lambda b: f"(case ctxr (\\ red more {b}))"),
     "red": ({"more"}, lambda b: f"(case [#unConstrData red] (\\ tag fields {b}))"), "own": ({"more"}, lambda b: f"(case more [u (\\ own dt {b})])"),
     "dat": ({"own"}, lambda b: f"(case dt [u [u (\\ creator dl _ _ _ {b})]])"), "rng": ({"ctx"}, lambda b: f"(case [#dropList 6 txr] (\\ range sg {b}))"),
     "fund": ({"find", "own", "lov"}, lambda b: f"(let (funded [#lessThanEqualsInteger {own}]) {b})")}
def final(style):
    pay = "[lov r]" if style == 0 else "[lov [#unValueData [#headList r]]]"
    return ("(case [#equalsData [cr (case (case tag [#tailList txr] [#lessThanEqualsInteger [#unIData (case [#unConstrData [cr range]] (\\ _ #headList))] [#unIData [#headList dl]]]) (case fields [find (\\ j [u (\\ q r [j (case [funded " + pay + "] creator q)])])] range))] (case sg [find (\\ x x) creator true])] unit)")
def orders(I, done=(), left=None):
    left = left if left is not None else frozenset(I)
    if not left: yield done; return
    for n in sorted(left):
        if I[n][0] <= set(done): yield from orders(I, done + (n,), left - {n})
if __name__ == "__main__":
    import time
    for style in (0, 1):
        I = items(style); best = {}; n = 0; t0 = time.time()
        # bytes strings only shift by what precedes lov: price only a sample of orders, keyed by the SET before lov (steps are the same for every order)
        for o in orders(I):
            i = o.index("lov"); key = (frozenset(o[:i]), o.index("ctx") < i)
            if key in best: continue
            b = final(style)
            for x in reversed(o): b = I[x][1](b)
            try: t = uplc.parse(b)
            except Exception as e: print(o, e); break
            n += 1; best[key] = (uplc.bits(t), o, b)
        m = sorted(best.values(), key=lambda x: x[0]); print("style", style, "orders by prefix", n, "bits seen", sorted({x[0] for x in m}), f"{time.time()-t0:.0f}s")
        for bits, o, b in m[:2]:
            nm = core.named(uplc.parse(b)); f = core.comp(nm); print(bits, round(core.award(bits, core.runtime(f))), o); open(f"order-{style}-{bits}.src", "w").write(b)
