"""Time-lock, second layout: swap's opener instead of the helper g (time-lock/w-0d26ba/p3.src, 687 bits)."""
SLOTS = {
 "tx": ["named", "chained"],
 "info": ["head", "tail"],
 "option": ["o", "value"],
 "kind": ["o", "head"],
 "fields": ["c7", "drop0"],
 "leftovers": ["lam", "end"],
 "opens": ["b", "case"],
 "last": ["b", "case"],
 "rest": ["flow", "named"],
 "cmp": ["lt", "le"],
 "loop": ["B", "C", "A", "T"],
 "key": ["data", "bytes"],
 "hname": ["no", "yes", "second", "both"],
}
BASE = dict(tx="named", info="head", option="o", kind="o", fields="c7", leftovers="lam", opens="b", last="b", rest="flow", cmp="lt", loop="B", key="data", hname="no")
def build(kind_, c):
    import pay
    B = "\\"; hd = lambda l: f"[#headList {l}]"; hc = lambda l: f"(case {l} ({B} h _ h))"
    F = "[#dropList 6 t]" if c["tx"] == "chained" else {"c7": f"(case [#unConstrData tx] ({B} _ [#dropList 7]))", "drop0": "[#dropList 7 (case [#unConstrData tx] #dropList)]"}[c["fields"]]
    if c["tx"] == "chained" and c["fields"] != "c7": return None
    S = f"[#unIData (case [#unConstrData kind] ({B} _ {'#headList' if c['last'] == 'b' else 'y (case y (' + B + ' h _ h))'}))]"; O = f"[#unIData {(hd if c['opens'] == 'b' else hc)('q')}]"
    out = "#headList" if c["rest"] == "flow" else "[#headList w]"; rest = "" if c["rest"] == "flow" else " w"
    chk = f"(case [#lessThanInteger {S} {O}] {out})" if c["cmp"] == "lt" else f"(case [#lessThanEqualsInteger {O} {S}] error {out})"
    # leftovers of range and lower bound, then of the option and the purpose
    R = f"[o [o ({B} kind _ _{rest} {chk})]]" if c["kind"] == "o" else f"({B} range{rest} " + chk.replace("[#unConstrData kind]", f"[#unConstrData [#headList (case [#unConstrData [#headList (case [#unConstrData range] #dropList)]] #dropList)]]") + ")"
    L = f"[#unListData (case {F} {R})]"; n = (c["option"] == "o") * 2 + (c["info"] == "tail"); lam = lambda k, b: f"({B} {'_ ' * k}{b})" if k else b
    if c["option"] == "value" and c["info"] == "tail": return None
    hit = "unit" if c["leftovers"] == "lam" else lam(n + (c["loop"] == "T"), "unit"); hit = lam(1, hit) if c["loop"] == "T" and c["leftovers"] == "lam" else hit
    E = "[#equalsData x owner]" if c["key"] == "data" else "[#equalsByteString [#unBData x] [#unBData owner]]"
    W = {"B": f"[({B} s (case {L} [s s])) ({B} s x r (case {E} (case r [s s]) {hit}))]", "C": f"[({B} s [(case {L} s) s]) ({B} x r s (case {E} [(case r s) s] {hit}))]",
         "A": f"[({B} s [s s {L}]) ({B} s l (case l ({B} x r (case {E} [s s r] {hit}))))]", "T": f"[({B} s [s s {L}]) ({B} s l (case l ({B} x (case {E} [s s] {hit}))))]"}[c["loop"]]
    K = f"[o ({B} owner q {'_ ' * n if c['leftovers'] == 'lam' else ''}{W})]"
    if c["option"] == "value": G = f"[{K} (case [#unConstrData [#headList (case [#unConstrData (case r ({B} _ #headList))] #dropList)]] ({B} _ #headList))]"
    else: G = f"[[o [o {K}]] (case r ({B} _ #headList))]" if c["info"] == "head" else f"(case [#tailList r] [o [o {K}]])"
    p = f"[o ({B} tx r {G})]" if c["tx"] == "named" else f"[o [o ({B} _ t r {G})]]"
    return pay.names(f"[({B} o {p}) ({B} k x (case (case [#unConstrData x] #dropList) k))]", c["hname"])
