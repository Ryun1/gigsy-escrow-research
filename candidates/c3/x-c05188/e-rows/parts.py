"""The escrow (best-10174's layout) from parts. build(choice) gives the program, or None when choices exclude each other.
Fixed, because exactness rests on it: the redeemer's fields choose the path, its tag what the path is given, award ends in #tailList, the refund's test waits for the start as a number (rows marked otherwise in memo.md)."""
import re
HOW = ["o", "pair", "drop", "snd"]
SLOTS = {
 "opener": ["pair", "drop", "snd", "all"],
 "ctx": HOW + ["list"], "tx": HOW + ["list"],
 "info": ["o", "pair", "snd", "list", "each", "second"], "infov": ["case", "value"],
 "some": HOW, "somev": ["case", "value"], "datum": HOW + ["list", "named"],
 "range": HOW + ["list"], "bound": HOW + ["list", "each", "const", "shut", "shut-const"], "elem": HOW + ["twice"],
 "red": ["early", "early-list", "datum", "core", "inner", "value"],
 "order": ["datum-range", "range-datum"],
 "g": ["case", "values"],
 "refund": ["number", "record", "whole", "swapped"], "start": ["first", "o", "drop0", "sndhead"], "dl": ["b", "case"],
 "winner": ["named", "fs", "o"], "cred": ["arg", "fields", "drop"], "slot": ["kt", "tag"],
 "outs": ["case", "head-tail", "case-case"], "value": ["o", "inside", "tail", "pair", "drop"], "own": ["r-own", "own-r"],
 "loop": ["pp", "last", "old", "raw"], "signers": ["W", "inline"], "payment": ["W", "inline"], "inputs": ["W", "inline"],
 "eqname": ["no", "yes"], "cname": ["no", "yes"], "mkname": ["no", "yes"], "raw": ["in", "out"], "pairs": ["no", "yes", "eat"], "left": ["front", "end"],
 "names": ["no", "N", "H", "NH", "F", "FN"],
}
BASE = dict(opener="pair", ctx="o", tx="o", info="o", infov="case", some="o", somev="case", datum="o", range="o", bound="o", elem="o", red="early", order="datum-range", g="case", refund="number", start="first", dl="b",
            winner="named", cred="arg", slot="kt", outs="case", value="o", own="r-own", loop="pp", signers="W", payment="W", inputs="W", eqname="no", cname="no", mkname="no", raw="in", pairs="no", left="front", names="no")   # best-10174
OLD = dict(BASE, names="N")                                                                                                                                                                       # n9
SKIP = "(\\ _ #headList)"; NONE = "[#unListData (data 81d87a80)]"      # [None], the same Data as the closed flag [True]
def build(c):
    op = c["opener"]
    if op == "drop" and c["info"] == "o": return None          # tag 1 would lose our own reference
    U = lambda x: f"[#unConstrData {x}]"
    def ox(how, K, X):
        if how == "o": return f"[O (\\ _ f8 (case f8 {K})) {X}]" if op == "all" else f"[O {K} {X}]"
        return {"pair": f"(case {U(X)} (\\ _ f9 (case f9 {K})))", "drop": f"(case (case {U(X)} #dropList) {K})", "snd": f"(case [#sndPair {U(X)}] {K})"}[how]
    def of(how, K):
        if how == "o": return f"[O (\\ _ f8 (case f8 {K}))]" if op == "all" else f"[O {K}]"
        return f"(\\ x9 {ox(how, K, 'x9')})"
    first = lambda x: f"(case {U(x)} {SKIP})"
    # the search
    hit = "#headList"
    def W_(test, raw):
        L = raw if c["raw"] == "out" else f"[#unListData {raw}]"
        return {"pp": f"(case {L} [(\\ p [p p]) (\\ s h t (case {test('h')} (case t [s s]) {hit}))])",
                "last": f"[(\\ s [(case {L} s) s]) (\\ h t s (case {test('h')} [(case t s) s] {hit}))]",
                "old": f"[(\\ s [s s {L}]) (\\ s l (case l (\\ h t (case {test('h')} [s s t] {hit}))))]",
                "raw": f"[(\\ p [p p]) (\\ s l (case l (\\ h t (case {test('h')} [s s t] {hit})))) {L}]"}[c["loop"]]
    WDEF = "(\\ test raw " + W_(lambda h: f"[test {h}]", "raw") + ")"
    un = (lambda x: f"[#unListData {x}]") if c["raw"] == "out" else (lambda x: x)
    if c["raw"] == "out" and c["g"] == "case": SIG_case = None
    # the signers and the redeemers map behind them
    EQ = "E" if c["eqname"] == "yes" else "[#equalsData cre]"; CR = {"list": "[#headList DD]", "named": first("d")}.get(c["datum"], "cre")
    EQ = EQ.replace("cre", CR)
    sh = (lambda h: f"[E {h}]") if c["eqname"] == "yes" else (lambda h: f"[#equalsData {CR} {h}]")
    if c["g"] == "case":
        if c["signers"] == "W":
            if c["raw"] == "out": return None
            RED = f"(case g [W {EQ}])"
        else: RED = "(case g (\\ gs " + W_(sh, "gs").replace("[#unListData gs]", "[#unListData gs]") + "))"
        if c["signers"] == "inline" and c["raw"] == "out": return None
    else: RED = (f"[W {EQ} {un('[#headList g]')} [#tailList g]]" if c["signers"] == "W" else f"[{W_(sh, un('[#headList g]'))} [#tailList g]]")
    # the transaction
    tx = c["tx"]
    if tx == "list":
        if c["outs"] != "case": return None
        INS, OUTS, RNG = "[#headList F]", "[#headList [#dropList 2 F]]", "[#dropList 7 F]"
    else: INS, RNG = "ins", "[#dropList 6 tx]"; OUTS = {"case": f"(case tx {SKIP})", "head-tail": "[#headList [#tailList tx]]", "case-case": "(case tx (\\ _ y (case y (\\ h _ h))))"}[c["outs"]]
    # our own value
    info = c["info"]; OWN = {"list": "[#headList D]", "each": first("i"), "second": first("i")}.get(info, "own")
    eq = lambda r: f"[#equalsData {r} {OWN}]" if c["own"] == "r-own" else f"[#equalsData {OWN} {r}]"
    v = c["value"]; res = "(constr 1 res)" if v != "inside" else "(case res [O (\\ _ l _ (constr 1 l))])"
    if v == "inside" and op == "all": return None
    if c["elem"] == "twice": T = f"(\\ i9 (case {eq(first('i9'))} false (constr 1 (case {U('i9')} (\\ _ #tailList)))))" if v != "inside" else None
    else: T = of(c["elem"], f"(\\ r res (case {eq('r')} false {res}))")
    if T is None: return None
    if c["inputs"] == "W": X = f"[W {T} {un(INS)}]"
    else: X = W_(lambda h: (f"{T[:-1]} {h}]" if T[0] == "[" else f"[{T} {h}]"), un(INS))
    V = X if v == "inside" else {"o": ox("o", SKIP, X), "tail": f"[#headList (case {U(X)} (\\ _ #tailList))]", "pair": ox("pair", SKIP, X), "drop": ox("drop", SKIP, X)}[v]
    # the range
    b = c["bound"]
    BND = {"list": "[#headList LL]", "each": first("low"), "const": first("low"), "shut": first(first("rg")), "shut-const": first(first("rg"))}.get(b, "bnd"); CL = {"list": "[#tailList LL]", "each": f"(case {U('low')} (\\ _ #tailList))", "shut": f"(case {U(first('rg'))} (\\ _ #tailList))", "const": NONE, "shut-const": NONE}.get(b, "closed")
    # the payment
    kt = "tag" if c["cred"] == "drop" else "kt"; sl = "tag" if c["slot"] == "tag" else kt
    if c["cred"] == "drop" and c["slot"] == "tag": return None      # the same program
    CN = c["cname"] == "yes"
    if CN and (sl != kt): return None
    con = lambda t, x: f"[C {x}]" if CN else f"[#constrData {t} {x}]"
    w = "[#headList fs]" if c["winner"] == "fs" else "w"
    PAYM = con(kt, f"[#mkCons {w} [#mkCons {V} [#mkCons {con(sl, 'ex')} {CL}]]]")
    PAY = f"[W [#equalsData {PAYM}] {un(OUTS)}]" if c["payment"] == "W" else W_(lambda h: f"[#equalsData P {h}]", un(OUTS))
    if c["payment"] == "inline": PAY = f"[(\\ P {PAY}) {PAYM}]"
    if CN: PAY = f"[(\\ C {PAY}) [#constrData {kt}]]"
    cr = first("w") if c["winner"] == "named" else "c9"
    KEY = {"arg": f"(case {U(cr)} (\\ kt {PAY}))", "fields": f"(case {U(cr)} (\\ kt cs [{PAY} cs]))", "drop": f"[{PAY} (case {U(cr)} #dropList)]"}[c["cred"]]
    chk = f"(case {sh(KEY)} #tailList)"
    A = {"named": f"(\\ w ex {chk})", "fs": of("o", f"(\\ c9 _ ex {chk})"), "o": f"(\\ w ex {ox('o', f'({chr(92)} c9 _ {chk})', 'w')})"}[c["winner"]]
    # the refund
    DL = f"[#unIData {ox('o', SKIP, 'd')}]" if c["datum"] == "named" else "[#unIData " + ({"b": "[#headList dl]", "case": "(case dl (\\ d _ d))"}[c["dl"]] if c["datum"] != "list" else {"b": f"(case DD {SKIP})", "case": "(case DD (\\ _ d (case d (\\ d _ d))))"}[c["dl"]]) + "]"
    ST = "[#unIData " + {"first": first(BND), "o": ox("o", "(\\ h _ h)", BND), "drop0": None, "sndhead": f"[#headList [#sndPair {U(BND)}]]"}[c["start"]] + "]" if c["start"] != "drop0" else None
    if ST is None: return None
    r = c["refund"]
    if r == "number": R, G = f"[#lessThanInteger {DL}]", f"(\\ _ {ST})"
    elif r == "record":
        if c["start"] != "first": return None
        R, G = of("o", f"(\\ s _ [#lessThanInteger {DL} [#unIData s]])"), f"(\\ _ {BND})"
    elif r == "whole": R, G = "(\\ x x)", f"(\\ _ [#lessThanInteger {DL} {ST}])"
    else: R, G = f"(\\ d [#lessThanInteger d {ST}])", f"(\\ _ {DL})"
    ARG = f"[(case tag #unMapData {G}) {RED}]"; PATH = f"(case fs {A} {R})"
    pos = c["red"]; open_red = lambda x, body: f"(case {U(x)} (\\ tag fs {body}))"
    CORE = f"[{PATH} {ARG}]"
    if pos == "inner": CORE = open_red("red", CORE)
    if c["left"] == "end" and (c["datum"] == "named" or c["infov"] == "value" or c["info"] != "o" or pos == "early-list" or c["order"] != "datum-range"): return None
    if c["datum"] == "named" and c["dl"] != "b": return None
    CORE = f"(case {CORE} error {'unit' if c['left'] == 'front' else '(' + chr(92) + ' ' + ('_ ' if c['somev'] == 'value' else '_ _ ') + '_ unit)'})"
    if pos == "core": CORE = open_red("red", CORE)
    if c["eqname"] == "yes": CORE = f"[(\\ E {CORE}) [#equalsData {CR}]]"
    def rng(body):
        if b[:4] == "shut": return f"(case {RNG} (\\ rg g {body}))" if c["range"] == "o" else "NO"
        if c["range"] == "list":
            if b == "const": return "NO"
            if b in ("list", "each"): lo = {"list": f"(\\ low (case {U('low')} (\\ _ LL {{}})))", "each": "(\\ low {})"}[b]
            else: lo = "(\\ low " + ox(b, "(\\ bnd closed {})", "low") + ")"
            return f"(case {RNG} (\\ rr (case {U('rr')} (\\ _ RR [{lo.format('(' + chr(92) + ' g ' + body + ')')} [#headList RR]]))))"
        if b == "list": K = f"(\\ low (case {U('low')} (\\ _ LL (\\ _ g {body}))))"
        elif b in ("each", "const"): K = f"(\\ low _ g {body})"
        else: K = of(b, f"(\\ bnd closed _ g {body})")
        return f"(case {RNG} {of(c['range'], K)})"
    def dat(body):
        sk = "nil " if c["somev"] == "value" else "nil _ "
        if c["datum"] == "list": K = f"(\\ d (case {U('d')} (\\ _ DD (\\ {sk}{body}))))"
        elif c["datum"] == "named": K = f"(\\ d {sk}{body})"
        else: K = of(c["datum"], f"(\\ cre dl {sk}{body})")
        if c["left"] == "end": K = K.replace("cre dl " + sk, "cre dl ", 1)
        S = of(c["some"], K); iv = "" if c["infov"] == "value" or pos in ("early-list",) else "_ "
        if c["left"] == "end": iv = ""
        opt = {"list": "[#tailList D]", "each": f"(case {U('i')} #dropList)"}.get(info, "opt")
        if info == "second": return f"(\\ i {iv}[{S} {ox('o', SKIP, 'i')}])" if c["somev"] == "value" else None
        go = f"(case {opt} {S})" if c["somev"] == "case" else f"[{S} [#headList {opt}]]"
        if info == "list": K = f"(\\ i (case {U('i')} (\\ _ D {f'({chr(92)} {iv}{go})' if iv else go})))"
        elif info == "each": K = f"(\\ i {iv}{go})"
        else: K = of(info, f"(\\ own opt {iv}{go})")
        return K
    # redeemer and purpose
    od = c["order"]
    inner = CORE
    if od == "datum-range": inner = rng(inner)
    if pos == "datum": inner = open_red("red", inner)
    I = dat(inner)
    if pos == "early-list": X = open_red("[#headList cr]", f"[{I} (case cr {SKIP})]") if c["infov"] == "case" else None
    elif pos == "value": X = None
    else:
        if c["infov"] == "case": use = f"(case more {I})"
        else: use = f"[{I} [#headList more]]"
        X = f"(case cr (\\ red (case {U('red')} (\\ tag fs more {use}))))" if pos == "early" else f"(case cr (\\ red more {use}))"
    if X is None or "NO" in X: return None
    if od == "range-datum": X = rng(X)
    if tx == "list": TXF = f"(\\ t (case {U('t')} (\\ _ F (\\ cr {X}))))"
    else: TXF = of(tx, f"(\\ ins tx cr {X})")
    if c["ctx"] == "list":
        p = f"(\\ ctx (case {U('ctx')} (\\ _ CF [{TXF} [#headList CF] [#tailList CF]])))"
    else: p = of(c["ctx"], TXF)
    if "NO" in p.replace("NONE", ""): return None
    if "[W " in p: p = f"[(\\ W {p}) {WDEF}]"
    OP = {"pair": "(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))", "drop": "(\\ k x (case (case [#unConstrData x] #dropList) k))", "snd": "(\\ k x (case [#sndPair [#unConstrData x]] k))", "all": "(\\ k x (case [#unConstrData x] k))"}
    OP = OP[op]
    if "[O " in p: p = f"[(\\ O {p}) {OP}]"
    if c["pairs"] == "yes":          # two openings in a row by one name
        if op == "all" or "[O [O " not in p: return None
        while (j := p.find("[O [O ")) >= 0:
            d = 0; e = j + 3
            while True:
                d += (p[e] in "([") - (p[e] in ")]")
                if d == 0: break
                e += 1
            p = p[:j] + "[OO " + p[j + 6:e] + p[e + 1:]
        q = "[(\\ O "; assert p.startswith(q); cut = p.rindex(") " + OP + "]")
        p = q + "[(\\ OO " + p[len(q):cut] + ") (\\ k [O [O k]])]" + p[cut:]
    if c["pairs"] == "eat":          # an opener of two that drops what the first record leaves
        return eat(p, OP, c)
    if c["mkname"] == "yes": p = "[(\\ MK " + p.replace("#mkCons", "MK") + ") #mkCons]"
    n = c["names"]
    if n == "F":
        p2 = firsts(p)
        if p2 == p: return None
        return f"[(\\ FF {p2}) (\\ y9 (case [#unConstrData y9] {SKIP}))]"
    if n == "FN":
        p2 = firsts(p)
        if p2 == p: return None
        return f"[(\\ N [(\\ FF {p2.replace(SKIP, 'N')}) (\\ y9 (case [#unConstrData y9] N))]) {SKIP}]"
    if n in ("N", "NH"): p = "[(\\ N " + p.replace(SKIP, "N") + ") " + SKIP + "]"
    if n in ("H", "NH"): p = "[(\\ HH " + p.replace("#headList", "HH") + ") #headList]"
    return p
def eat(p, OP, c):
    if any(c[k] != "o" for k in ("some", "datum", "range", "bound")) or c["left"] != "front" or c["somev"] != "case" or c["names"] != "no" or c["mkname"] != "no" or c["opener"] == "all": return None
    for a, b in (("[O [O (\\ cre dl nil _ ", "(\\ cre dl _ "), ("[O [O (\\ bnd closed _ g ", "(\\ bnd closed g ")):
        j = p.index(a); d = 0; e = j + 3
        while True:
            d += (p[e] in "([") - (p[e] in ")]")
            if d == 0: break
            e += 1
        p = p[:j] + "[DE " + b + p[j + len(a):e] + p[e + 1:]
    q = "[(\\ O "; cut = p.rindex(") " + OP + "]")
    return q + "[(\\ DE " + p[len(q):cut] + ") (\\ k [O (\\ y _ [O k y])])]" + p[cut:]
def firsts(s):
    pat, tl = "(case [#unConstrData ", "] " + SKIP + ")"; j = s.find(pat)
    while j >= 0:
        a = b = j + len(pat); dep = 0
        while True:
            if s[b] in "([": dep += 1
            elif s[b] in ")]":
                if dep == 0: break
                dep -= 1
            b += 1
        if s[b:b + len(tl)] == tl: return firsts(s[:j] + "[FF " + s[a:b] + "]" + s[b + len(tl):])
        j = s.find(pat, j + 1)
    return s
