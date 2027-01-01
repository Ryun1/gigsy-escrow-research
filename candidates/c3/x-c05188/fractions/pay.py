"""Swap and shop from parts. build(kind, choice) gives the program, or None when the choices exclude each other."""
SLOTS = {
 "opener": ["drop", "pair"],
 "ctx": ["oo", "tx-last"],
 "info": ["tail", "case", "head", "tail-head"],
 "purpose": ["o", "skip", "hand", "value"],
 "option": ["o", "field"],
 "nils": ["lam", "end"],
 "place": ["outside", "inside"],
 "loop": ["B", "C", "A", "T"],
 "test": ["and", "amount-first", "maker", "maker-p", "two-misses", "lt"],
 "walk": ["1", "2", "out1", "out2", "drop2"],
 "guard": ["value", "name", "policy", "amount", "outs", "info", "error", "end", "choose"],
 "map": ["d8", "case8", "tail7", "case7", "from9"],
 "outs": ["case", "head-tail", "case-case", "r7", "r6"],
 "head": ["b", "case"],
 "second": ["b", "case"],
 "lookup": ["app", "constr"],
 "coin": ["lookup", "walk"],
 "hname": ["no", "yes", "second", "both"],
 "output": ["o", "hand", "pair"],
}
SWAP = dict(opener="drop", ctx="oo", info="tail", purpose="o", option="o", nils="lam", place="outside", loop="B", test="and", walk="1", guard="value",
            map="d8", outs="case", head="b", second="b", lookup="app", coin="lookup", hname="no", output="o")
OLD = dict(SWAP, walk="out2", guard="error", nils="end")          # candidates/c3/swap/best-6321.src
SHOP = dict(SWAP, loop="C")
SHOPOLD = dict(SHOP, guard="error", loop="B")
def names(p, how):
    if how in ("second", "both"): p = "[(\\ h2 " + p.replace("(\\ _ #headList)", "h2") + ") (\\ _ #headList)]"
    if how in ("yes", "both"): p = "[(\\ hh " + p.replace("#headList", "hh") + ") #headList]"
    return p
def build(kind, c):
    S = c.get
    if c["purpose"] != "value" and (c["opener"] == "drop") == (c["purpose"] == "skip"): return None
    if c["purpose"] == "value" and (c["info"] not in ("head", "tail-head")): return None
    if kind == "shop" and (c["walk"] != "1" or c["second"] != "b" or c["guard"] in ("name", "policy") or c["test"] == "maker-p"): return None
    if kind == "swap" and c["coin"] != "lookup": return None
    hd = lambda l: f"[#headList {l}]" if c["head"] == "b" else f"(case {l} (\\ h _ h))"
    sec = lambda l: f"(case {l} (\\ _ #headList))" if c["second"] == "b" else f"(case {l} (\\ _ y (case y (\\ h _ h))))"
    # redeemers and outputs
    outs, wrap = {"case": ("(case t (\\ _ #headList))", "%s"), "head-tail": ("[#headList [#tailList t]]", "%s"), "case-case": ("(case t (\\ _ y (case y (\\ h _ h))))", "%s"),
                  "r7": ("[#headList w]", "(case t (\\ _ w %s))"), "r6": ("outs", "(case t (\\ _ w (case w (\\ outs w %s))))")}[c["outs"]]
    n = {"r7": 7, "r6": 6}.get(c["outs"])
    if n and c["map"] not in ("d8", "case8"): return None
    l, n = ("w", n) if n else ("t", 8)
    M = {"d8": f"[#headList [#dropList {n} {l}]]", "case8": f"(case [#dropList {n} {l}] (\\ h _ h))", "tail7": "[#headList [#dropList 7 [#tailList t]]]",
         "case7": "[#headList (case t (\\ _ [#dropList 7]))]", "from9": "(case [#dropList 7 t] (\\ _ #headList))"}[c["map"]]
    M = f"[#unMapData {M}]"; P = f"(case {M} (\\ _ #chooseList))"; G = c["guard"]
    if G == "outs":
        if c["outs"] != "case": return None
        outs = f"(case [#tailList t] {P})"
    L = f"[#unListData {outs}]"
    val = f"(case v {P})" if G == "value" else hd("v")
    # the amount test
    cmp = lambda want, have: f"[#lessThanInteger {have} {want}]" if c["test"] == "lt" else f"[#lessThanEqualsInteger {want} {have}]"
    look = lambda p, n: f"[#lookupCoin {p} {n} [#unValueData {val}]]" if c["lookup"] == "app" else f"(case (constr 0 {p} {n} [#unValueData {val}]) #lookupCoin)"
    outer = "%s"; W = "%s"
    if kind == "shop":
        want = f"[#unIData {f'(case f {P})' if G == 'amount' else hd('f')}]"
        if c["coin"] == "walk":
            if c["lookup"] != "app": return None
            have = f"(case (case [#unMapData {val}] (\\ p _ p)) (\\ _ z (case (case [#unMapData z] (\\ p _ p)) (\\ _ #unIData))))"
        else: have = look("$", "$")
        X = cmp(want, have)
    else:
        k = c["walk"]
        if k == "drop2":
            if c["second"] != "b" or c["test"] == "maker-p": return None
            pol = f"(case f {P})" if G == "policy" else hd("f"); nam = f"(case [#tailList f] {P})" if G == "name" else "(case f (\\ _ #headList))"
            am = f"(case [#dropList 2 f] {P})" if G == "amount" else hd("[#dropList 2 f]")
            X = cmp(f"[#unIData {am}]", look(f"[#unBData {pol}]", f"[#unBData {nam}]"))
        else:
            pol = f"(case f {P})" if G == "policy" else "p"; two = k in ("2", "out2")
            if two and (G == "name" or c["second"] != "b"): return None
            nam = "n" if two else f"(case g {P})" if G == "name" else hd("g")
            am = (f"(case q {P})" if G == "amount" else hd("q")) if two else f"(case [#tailList g] {P})" if G == "amount" else sec("g")
            X = cmp(f"[#unIData {am}]", look(f"[#unBData {pol}]", f"[#unBData {nam}]"))
            W = "(case f (\\ p g (case g (\\ n q %s))))" if two else "(case f (\\ p g %s))"
            if k[:3] == "out": outer, W = W, "%s"
    # leftovers and the ending
    nil = (c["info"] in ("tail", "case")) + (c["purpose"] != "value") + (c["option"] == "o"); hit = "unit"; miss = {"B": "(case r [s s])", "C": "[(case r s) s]", "A": "[s s r]", "T": "[s s]"}[c["loop"]]
    lam = lambda k, b: f"(\\ {'_ ' * k}{b})" if k else b
    if G == "end": hit = f"(case [#tailList {M}] error unit)"
    if G == "choose":
        if c["nils"] != "end": return None
        hit = f"[(case {M} (\\ _ #chooseList)) unit]"
    if G == "info":
        if c["info"] != "head" or c["purpose"] == "value": return None
    if c["nils"] == "end":
        if c["place"] == "inside": return None
        hit = lam(nil - (G == "choose"), hit)
    if c["loop"] == "T": hit = lam(1, hit) if c["nils"] == "lam" else "(\\ _ " + hit[3:] if hit.startswith("(\\") else lam(1, hit)
    if c["loop"] == "T" and c["test"] == "two-misses": pass
    E = "[#equalsData a m]"; T = c["test"]
    if T == "and": case = f"(case (case {E} false {W % X}) {miss} {hit})"
    elif T == "amount-first": case = f"(case (case {W % X} false {E}) {miss} {hit})"
    elif T == "maker": case = f"(case [#equalsData a (case {W % X} inp m)] {miss} {hit})"
    elif T == "maker-p": case = f"(case [#equalsData a {W % f'(case {X} p m)'}] {miss} {hit})"
    elif T == "two-misses": case = f"(case {E} {miss} {W % f'(case {X} {miss} {hit})'})"
    else: case = f"(case (case {E} true {W % X}) {hit} {miss})"
    # the chain from the info to the datum's fields
    jun = "_ " * nil if c["nils"] == "lam" else ""
    def chain(body):
        K = f"[o (\\ m f {jun}{outer % body})]"
        if c["purpose"] == "value":      # the option, or the datum, taken out as a value: nothing left over
            I = "(case i (\\ _ #headList))" if c["info"] == "head" else "[#headList [#tailList i]]"; I = f"[#headList (case [#unConstrData {I}] #dropList)]"
            return f"[[o {K}] {I}]" if c["option"] == "o" else f"[{K} (case [#unConstrData {I}] (\\ _ #headList))]"
        K = f"[o {K}]" if c["option"] == "o" else f"(\\ y [{K} (case [#unConstrData y] (\\ _ #headList))])"
        K = {"o": f"[o {K}]", "skip": f"[o (\\ _ y (case y {K}))]", "hand": f"(\\ y (case (case [#unConstrData y] #dropList) {K}))"}[c["purpose"]]
        if G == "info": return f"[{K} (case [#tailList i] {P})]"
        return {"tail": f"(case [#tailList i] {K})", "case": f"(case i (\\ _ y (case y {K})))", "head": f"[{K} (case i (\\ _ #headList))]", "tail-head": f"[{K} [#headList [#tailList i]]]"}[c["info"]]
    F = {"B": f"[(\\ s (case {L} [s s])) (\\ s [o (\\ a v r %s)])]", "C": f"[(\\ s [(case {L} s) s]) [o (\\ a v r s %s)]]",
         "A": f"[(\\ s [s s {L}]) (\\ s l (case l [o (\\ a v r %s)]))]", "T": f"[(\\ s [s s {L}]) (\\ s l (case l [o (\\ a v %s)]))]"}[c["loop"]]
    if c["output"] != "o":       # the output opened without the shared opener
        if c["loop"] not in ("B", "C"): return None
        x = {"hand": ("(case (case [#unConstrData x] #dropList) ", ")"), "pair": ("(case [#unConstrData x] (\\ _ z (case z ", ")))")}[c["output"]]
        F = f"[(\\ s (case {L} [s s])) (\\ s x r {x[0]}(\\ a v %s){x[1]})]" if c["loop"] == "B" else f"[(\\ s [(case {L} s) s]) (\\ x r s {x[0]}(\\ a v %s){x[1]})]"
    err = (lambda b: f"(case [#tailList {M}] error {b})") if G == "error" else lambda b: b
    if c["ctx"] == "tx-last":
        if c["place"] == "inside" or c["nils"] == "end" and G == "choose": pass
        if c["place"] == "inside": return None
        prog = f"[o (\\ tx i {chain('[o (' + chr(92) + ' inp t ' + wrap % err(F % case) + ') tx]')})]"
    elif c["place"] == "outside": prog = f"[o [o (\\ inp t i {wrap % chain(err(F % case))})]]"
    else: prog = f"[o [o (\\ inp t i {wrap % err(F % chain(case))})]]"
    op = {"drop": "(\\ k x (case (case [#unConstrData x] #dropList) k))", "pair": "(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))"}[c["opener"]]
    prog = f"[(\\ o {prog}) {op}]"
    prog = names(prog, c["hname"])
    return prog
