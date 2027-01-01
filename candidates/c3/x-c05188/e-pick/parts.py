"""The pick frame of the escrow (e-sign/pick.src) from parts, after e-rows/parts.py. build(choice) gives the program, or None when choices exclude each other.
frame  pick   [(case fs A R) [(case tag G0 G1) RED]]          the tag chooses what the path is given
       swap   [(case tag EQ T1) [(case fs A R) RED]]          the path runs first, the tag chooses the test on what it hands back (a key or a time)
       both   [(case fs A R) MAP], the refund asks its tag by a case of its own, the award's is proved in a slot of the payment
       null   [(case tag (case fs A) R) MAP], the refund returns its fields, [] is good
       open   pick-open
       two-a  [(\\ m [(case tag EQ T1) (case fs A Q)]) RED]     the map is named once outside both paths (e-tag/two-a.src; map=split is two-t)
       two-b  [(\\ m [(case fs A T) (case tag cre Q)]) RED]    (e-tag/two-b.src)
       d6     e-pairs/d6b.src: the tag picks a list, one case on it gives the deadline or the poster's key
       ift-*  x-9ee18e/oneredeemer/ift-constr.src, ift-unit.src: (case MAP [#ifThenElse SAME]) is the tail if the keys differ
cred   hit    the payment's hit takes the credential from the address, #dropList's opener proves its tag; the payment's tags are the redeemer's
ours   where our own reference comes from when the opener drops it: the purpose again, the redeemers map's only key
map    how the award sees the map: m, its tail, or the picker itself (made)
rtag   how a refund's tag is proved in the frame both: none is WRONG and only a start (coord-f46f26/repair/two/pick-tagex.src)
       case   (case tag error ..)        mk, dd   the deadline as element tag of the datum's fields, list made again or named
one    one redeemer: by the pick, by #tailList, or by case on the tail"""
HOW = ["o", "pair", "drop", "snd"]
SLOTS = {
 "frame": ["pick", "swap", "both", "null", "open", "flag", "two-a", "two-b", "d6", "ift-constr", "ift-unit"], "map": ["m", "tail", "tailcase", "made", "early", "split", "pk", "list", "list-case", "list-pair"], "one": ["pick", "test", "testcase"],
 "winner": ["o", "pair", "drop", "snd", "fs", "first", "fsplain"],
 "refund": ["number", "swapped", "flip", "whole", "record", "record-drop", "hands", "hands-lit", "eaten"], "rtag": ["none", "case", "mk", "dd"], "start": ["first", "o", "sndhead"], "dl": ["b", "case"],
 "opener": ["pair", "drop", "snd", "all"],
 "ctx": HOW + ["list"], "tx": HOW + ["list"],
 "info": ["o", "pair", "snd", "list", "each", "second", "straight", "head"], "ours": ["info", "more", "key", "key-case", "whole"], "infov": ["case", "value"],
 "some": HOW, "somev": ["case", "value"], "datum": HOW + ["list", "named"],
 "range": HOW + ["list"], "bound": HOW + ["list", "each", "const", "shut", "shut-const"], "elem": HOW + ["twice"],
 "red": ["early", "early-list", "datum", "core", "inner"], "order": ["datum-range", "range-datum"], "place": ["out", "in"],
 "g": ["case", "values"], "cred": ["arg", "fields", "drop", "hit"], "slot": ["kt", "inner", "outer", "miss"],
 "outs": ["case", "head-tail", "case-case", "fee"], "value": ["o", "inside", "tail", "pair", "drop", "nest"], "own": ["r-own", "own-r"],
 "loop": ["pp", "last", "old", "raw", "knot", "bool"], "signers": ["W", "inline"], "payment": ["W", "inline"], "inputs": ["W", "inline"],
 "eqname": ["no", "yes"], "cname": ["no", "yes"], "mkname": ["no", "yes"], "raw": ["in", "out"], "pairs": ["no", "yes", "eat"], "left": ["front", "end"],
 "names": ["no", "N", "H", "NH", "F", "FN", "FO", "FON", "I", "IN"],
}
PICK0 = {k: v[0] for k, v in SLOTS.items()}          # pick.src
TWOA = dict(PICK0, frame="two-a")          # e-tag/two-a.src
BASE = dict(PICK0, frame="d6", map="list", one="test", winner="first")          # e-pairs/d6b.src
SKIP = "(\\ _ #headList)"; NONE = "[#unListData (data 81d87a80)]"
def end_of(p, j):
    d = 0
    while True:
        d += (p[j] in "([") - (p[j] in ")]"); j += 1
        if d == 0: return j
def build(c):
    op = c["opener"]
    if op == "drop" and c["info"] == "o" or (c["info"] == "straight") != (c["ours"] != "info"): return None
    if c["info"] == "straight" and op != "drop" or c["cred"] == "hit" and (op != "drop" or c["frame"] in ("both", "flag") or c["slot"] != "kt"): return None
    ours = c["ours"]
    U = lambda x: f"[#unConstrData {x}]"
    def ox(how, K, X):
        if how == "o": return f"[O (\\ _ f8 (case f8 {K})) {X}]" if op == "all" else f"[O {K} {X}]"
        return {"pair": f"(case {U(X)} (\\ _ f9 (case f9 {K})))", "drop": f"(case (case {U(X)} #dropList) {K})", "snd": f"(case [#sndPair {U(X)}] {K})"}[how]
    def of(how, K):
        if how == "o": return f"[O (\\ _ f8 (case f8 {K}))]" if op == "all" else f"[O {K}]"
        return f"(\\ x9 {ox(how, K, 'x9')})"
    first = lambda x: f"(case {U(x)} {SKIP})"
    fr, mp, one, wi, ref = c["frame"], c["map"], c["one"], c["winner"], c["refund"]
    # the search
    hit = "#headList"
    def W_(test, raw):
        L = raw if c["raw"] == "out" else f"[#unListData {raw}]"
        return {"pp": f"(case {L} [(\\ p [p p]) (\\ s h t (case {test('h')} (case t [s s]) {hit}))])",
                "knot": f"(case {L} [KN (\\ s h t (case {test('h')} (case t [KN s]) {hit}))])",
                "bool": f"(case {L} [(\\ p [p p]) (\\ s h (case {test('h')} (\\ t (case t [s s])) {SKIP}))])",
                "last": f"[(\\ s [(case {L} s) s]) (\\ h t s (case {test('h')} [(case t s) s] {hit}))]",
                "old": f"[(\\ s [s s {L}]) (\\ s l (case l (\\ h t (case {test('h')} [s s t] {hit}))))]",
                "raw": f"[(\\ p [p p]) (\\ s l (case l (\\ h t (case {test('h')} [s s t] {hit})))) {L}]"}[c["loop"]]
    WDEF = "(\\ test raw " + W_(lambda h: f"[test {h}]", "raw") + ")"
    un = (lambda x: f"[#unListData {x}]") if c["raw"] == "out" else (lambda x: x)
    EQ = "E" if c["eqname"] == "yes" else "[#equalsData cre]"; CR = {"list": "[#headList DD]", "named": first("d")}.get(c["datum"], "cre")
    EQ = EQ.replace("cre", CR); sh = (lambda h: f"[E {h}]") if c["eqname"] == "yes" else (lambda h: f"[#equalsData {CR} {h}]")
    if c["g"] == "case":
        if c["raw"] == "out": return None
        RED = f"(case g [W {EQ}])" if c["signers"] == "W" else "(case g (\\ gs " + W_(sh, "gs") + "))"
    else: RED = (f"[W {EQ} {un('[#headList g]')} [#tailList g]]" if c["signers"] == "W" else f"[{W_(sh, un('[#headList g]'))} [#tailList g]]")
    tx = c["tx"]
    if tx == "list":
        if c["outs"] != "case": return None
        INS, OUTS, RNG = "[#headList F]", "[#headList [#dropList 2 F]]", "[#dropList 7 F]"
    else: INS, RNG = "ins", "[#dropList 6 tx]"; OUTS = {"case": f"(case tx {SKIP})", "head-tail": "[#headList [#tailList tx]]", "case-case": "(case tx (\\ _ y (case y (\\ h _ h))))"}.get(c["outs"])
    # our own value
    info = c["info"]; OWN = {"list": "[#headList D]", "each": first("i"), "second": first("i"), "straight": {"more": first("[#headList more]"), "key": first("[#fstPair p8]"), "key-case": f"(case p8 (\\ u8 _ {first('u8')}))", "whole": "?"}.get(ours)}.get(info, "own")
    if ours in ("key", "key-case", "whole") and not (c["frame"] == "d6" and c["map"] == "list-pair"): return None
    if ours == "whole": eq = lambda r: f"[#equalsData [#constrData 1 [#mkCons {r} nil]] [#fstPair p8]]"
    else: eq = lambda r: f"[#equalsData {r} {OWN}]" if c["own"] == "r-own" else f"[#equalsData {OWN} {r}]"
    v = c["value"]
    if c["loop"] == "bool" and v != "nest": return None          # the rest lies on the stack, so every test has to answer with a plain bool
    miss = "tag" if c["slot"] == "miss" else "false"
    def search(res):
        if c["elem"] == "twice":
            if v in ("inside", "nest"): return None
            T = f"(\\ i9 (case {eq(first('i9'))} {miss} (constr 1 (case {U('i9')} (\\ _ #tailList)))))"
        else: T = of(c["elem"], f"(\\ r res (case {eq('r')} {miss} {res}))")
        if c["inputs"] == "W": return f"[W {T} {un(INS)}]"
        return W_(lambda h: (f"{T[:-1]} {h}]" if T[0] == "[" else f"[{T} {h}]"), un(INS))
    if v == "inside" and op == "all": return None
    if v == "nest": V = ox("o", SKIP, "[#headList res]")
    else:
        X = search("(constr 1 res)" if v != "inside" else "(case res [O (\\ _ l _ (constr 1 l))])")
        if X is None: return None
        V = X if v == "inside" else {"o": ox("o", SKIP, X), "tail": f"[#headList (case {U(X)} (\\ _ #tailList))]", "pair": ox("pair", SKIP, X), "drop": ox("drop", SKIP, X)}[v]
    b = c["bound"]
    BND = {"list": "[#headList LL]", "each": first("low"), "const": first("low"), "shut": first(first("rg")), "shut-const": first(first("rg"))}.get(b, "bnd"); CL = {"list": "[#tailList LL]", "each": f"(case {U('low')} (\\ _ #tailList))", "shut": f"(case {U(first('rg'))} (\\ _ #tailList))", "const": NONE, "shut-const": NONE}.get(b, "closed")
    # the payment
    kt = "tag" if c["cred"] in ("drop", "hit") else "kt"; CN = c["cname"] == "yes"
    s1, s2 = {"kt": (kt, kt), "inner": (kt, "tag"), "outer": ("tag", kt), "miss": (kt, kt)}[c["slot"]]
    if c["cred"] == "drop" and c["slot"] in ("inner", "outer"): return None
    if CN and s1 != s2: return None
    con = lambda t, x: f"[C {x}]" if CN else f"[#constrData {t} {x}]"
    w = "[#headList fs]" if wi in ("fs", "fsplain") else "w"
    if w != "w" and (fr == "null"): return None
    PAYM = con(s1, f"[#mkCons {w} [#mkCons {V} [#mkCons {con(s2, 'ex')} {CL}]]]")
    def pay(outs): return f"[W [#equalsData {PAYM}] {un(outs)}]" if c["payment"] == "W" else W_(lambda h: f"[#equalsData P {h}]", un(outs))
    if c["outs"] == "fee":
        if c["payment"] != "W" or c["raw"] == "out": return None
        PAY = f"[{SKIP} (case tx (\\ _ os (case os [W [#equalsData {PAYM}]])))]"
    else: PAY = pay(OUTS)
    if c["payment"] == "inline": PAY = f"[(\\ P {PAY}) {PAYM}]"
    if v == "nest": PAY = search(f"[(\\ _ true) {PAY}]")
    if CN: PAY = f"[(\\ C {PAY}) [#constrData {kt}]]"
    # the map, the pick, the winner's address
    CH = "(\\ _ #chooseList)"
    if fr == "pick":
        if 1:
            G0, PICK, TAIL, LST = {"m": ("#unMapData", f"(case m {CH})", "[#tailList m]", "m"), "tail": ("(\\ r [#tailList [#unMapData r]])", "[#chooseList m]", "m", None),
              "tailcase": ("(\\ r (case [#unMapData r] (\\ _ t t)))", "[#chooseList m]", "m", None), "made": (f"(\\ r (case [#unMapData r] {CH}))", "m", None, None), "early": (None,) * 4, "split": (None,) * 4, "list": (None,) * 4, "list-case": (None,) * 4, "list-pair": (None,) * 4, "pk": ("", "m", None, None)}[mp]
            if G0 is None: return None
    if fr in ("swap", "both", "null", "flag", "two-a", "two-b"):          # the path gets the map itself
        MARG, PICK, TAIL, LST = {"m": (RED, f"(case [#unMapData m] {CH})", "[#tailList [#unMapData m]]", "[#unMapData m]"), "early": (f"[#unMapData {RED}]", f"(case m {CH})", "[#tailList m]", "m"),
          "tail": (f"[#tailList [#unMapData {RED}]]", "[#chooseList m]", "m", None), "made": (f"(case [#unMapData {RED}] {CH})", "m", None, None), "tailcase": (None,) * 4, "list": (None,) * 4, "list-case": (None,) * 4, "list-pair": (None,) * 4, "split": (f"[#unMapData {RED}]", "[#chooseList m]", "m", None), "pk": (None,) * 4}[mp]
        if MARG is None: return None
    if fr == "d6":
        if one != "test" or mp[:4] != "list" or ref != "number": return None
        PICK = TAIL = LST = None
    elif mp[:4] == "list": return None
    if fr[:3] == "ift":
        if one != "test" or mp != "m" or ref != "number" or w != "w": return None
        PICK = TAIL = LST = None
    if fr == "open":
        if mp != "m" or one != "pick" or ref != "number": return None
        PICK = "[#chooseList mt]"
    if one == "pick":
        if wi in HOW: cr = ox(wi, PICK, "w")
        elif wi == "fs": cr = f"[{PICK} c9 z9]"
        else: return None
    else:
        cr = {"first": first("w"), "o": ox("o", "(\\ h _ h)", "w"), "snd": f"[#headList [#sndPair {U('w')}]]", "fsplain": "c9"}.get(wi)
        if cr is None or fr == "open": return None
    if c["cred"] == "hit" and (one != "pick" and wi != "first" or one == "pick" and wi != "o" or w != "w"): return None
    KEY = f"[O {PICK if one == 'pick' else '(' + chr(92) + ' h _ h)'} (case {U('w')} (\\ _ {PAY}))]" if c["cred"] == "hit" else {"arg": f"(case {U(cr)} (\\ kt {PAY}))", "fields": f"(case {U(cr)} (\\ kt cs [{PAY} cs]))", "drop": f"[{PAY} (case {U(cr)} #dropList)]"}[c["cred"]]
    def guard(x):
        if one == "pick": return x
        if one == "test": return TAIL and f"(case {TAIL} error {x})"
        return f"(case {LST} (\\ _ t9 (case t9 error {x})))" if LST else (f"(case {TAIL} error {x})" if False else None)
    VAL = {"swap": KEY, "two-a": KEY, "two-b": f"[#equalsData {KEY}]", "d6": f"[#equalsData {KEY}]", "ift-constr": f"[#ifThenElse {sh(KEY)}]", "ift-unit": f"[#ifThenElse {sh(KEY)}]"}.get(fr) or sh(KEY)
    body = VAL if fr == "d6" or fr[:3] == "ift" else guard(VAL)
    if body is None: return None
    sp = "_ " if mp == "split" else ""          # split: the map's list is opened by case, head thrown away, tail kept
    pm = "" if fr in ("two-a", "two-b", "d6", "ift-constr", "ift-unit") else sp + "m "
    if fr != "open": A = f"(\\ w ex {pm}{body})" if w == "w" else of("o", f"(\\ c9 {'z9' if wi == 'fs' else '_'} ex {pm}{body})")
    # the refund: false is good
    if c["rtag"] != "none" and fr != "both": return None
    DLR = {"b": "[#headList dl]", "case": "(case dl (\\ d _ d))"}[c["dl"]] if c["datum"] != "list" else {"b": f"(case DD {SKIP})", "case": "(case DD (\\ _ d (case d (\\ d _ d))))"}[c["dl"]]
    DL = f"[#unIData {ox('o', SKIP, 'd')}]" if c["datum"] == "named" else f"[#unIData {DLR}]"
    ST = "[#unIData " + {"first": first(BND), "o": ox("o", "(\\ h _ h)", BND), "sndhead": f"[#headList [#sndPair {U(BND)}]]"}[c["start"]] + "]"
    LE = "#lessThanEqualsInteger"; COMP = f"[{LE} {ST} {DL}]"
    if ref[:5] == "hands" and (c["datum"] in ("list", "named") or c["start"] != "first" or c["dl"] != "b"): return None
    if ref[:6] == "record" and c["start"] != "first": return None
    HD = f"(\\ h [{LE} [#unIData (case {U(BND)} {'(' + chr(92) + ' _ h)' if ref == 'hands' else SKIP})] [#unIData [h dl]]])"
    # first what looks at the answer, then what gives it
    T, Q = {"number": (f"[{LE} {ST}]", DL), "swapped": (f"(\\ d [{LE} {ST} d])", DL), "flip": (f"(\\ s [{LE} s {DL}])", ST), "whole": ("(\\ x x)", COMP),
            "record": (of("o", f"(\\ s _ [{LE} [#unIData s] {DL}])"), BND), "record-drop": (of("drop", f"(\\ s _ [{LE} [#unIData s] {DL}])"), BND), "hands": (HD, "#headList"), "hands-lit": (HD, "#headList"), "eaten": (f"(\\ s [{LE} s {DL}])", None)}[ref]
    E2 = "unit"
    if ref == "eaten":          # tag 1 opens the bound and throws the map away inside
        if fr != "pick" or mp != "m" or c["start"] != "first": return None
        CORE = f"[(case fs {A} {T}) [(case tag (\\ _ #unMapData) {of('o', '(' + chr(92) + ' s _ _ [#unIData s])')}) {BND} {RED}]]"
    elif fr == "pick" and mp == "pk": CORE = f"[(case fs {A} {T}) (case [#unMapData {RED}] (\\ _ (case tag #chooseList (\\ _ {Q}))))]"          # e-tag/p-pk.src
    elif fr == "pick": CORE = f"[(case fs {A} {T}) [(case tag {G0} (\\ _ {Q})) {RED}]]"
    elif fr[:3] == "ift":
        G9, T9 = (f"(constr 0 {ST})", f"[#lessThanInteger {DL}]") if fr == "ift-constr" else ("unit", f"[#lessThanInteger {DL} {ST}]")
        CORE = f"(case [(case tag #unMapData (\\ _ {G9})) {RED}] (case fs {A} {T9}))"; E2 = "error unit"
    elif fr == "d6":
        if c["datum"] in ("list", "named") or c["dl"] != "b": return None
        S9 = "(\\ d8 _ [#unIData d8])"
        if mp == "list-pair": CORE = f"(case [#unMapData {RED}] (\\ p8 t [(case fs {A} {T}) (case (case tag t dl) {S9} cre)]))"
        else:
            L9 = f"[(case tag #tailList (\\ _ dl)) [#unMapData {RED}]]" if mp == "list" else f"(case [#unMapData {RED}] (\\ _ t (case tag t dl)))"
            CORE = f"[(case fs {A} {T}) (case {L9} {S9} cre)]"
    elif fr[:3] == "two":
        B = f"[(case tag {EQ} {T}) (case fs {A} {Q})]" if fr == "two-a" else f"[(case fs {A} {T}) (case tag {CR} {Q})]"
        CORE = f"(case {MARG} (\\ _ m {B}))" if sp else f"[(\\ m {B}) {MARG}]"
    elif fr == "swap":
        P9 = f"(case fs {A} (\\ {sp}_ {Q}))"; CORE = f"[(case tag {EQ} {T}) " + (f"(case {MARG} {P9})]" if sp else f"[{P9} {MARG}]]")
    elif fr in ("both", "flag"):
        if ref != "whole" or c["cred"] != "drop": return None          # the award's tag stands in both places of the payment; in one alone `Constr 1 [winner, hash]` gets through (e-tag/memo.md)
        rt = c["rtag"]; SEL = "fs"
        if sp and fr == "flag": return None
        if fr == "flag":          # a refund's redeemer is Constr 1 [], the same Data as the lower bound's closed flag
            if rt != "none": return None
            SEL = f"[#equalsData red [#headList {CL}]]"; CORE = f"[(case {SEL} (case fs {A}) (\\ _ {COMP})) {MARG}]"
        else:
            if rt in ("mk", "dd"):
                if c["dl"] != "b" or (rt == "mk") == (c["datum"] in ("list", "named")): return None
                LD = {"list": "DD", "named": f"[#sndPair {U('d')}]"}.get(c["datum"], "[#mkCons cre dl]")
                COMP = f"[{LE} {ST} [#unIData [#headList [#dropList tag {LD}]]]]"
            CORE = f"[(case fs {A} " + (f"(case tag error (\\ {sp}_ {COMP}))" if rt == "case" else f"(\\ {sp}_ {COMP})") + (")" if sp else f") {MARG}]")
            if sp: CORE = f"(case {MARG} {CORE[1:]})"
    elif fr == "null":
        if ref != "whole" or sp: return None
        CORE = f"[(case tag (case fs {A}) (\\ _ (case {COMP} fs))) {MARG}]"; E2 = "unit unit"
    else:
        CORE = f"[(case tag #unMapData (\\ _ {COMP})) {RED}]"
    pos = c["red"]; open_red = lambda x, body: f"(case {U(x)} (\\ tag fs {body}))"
    if fr == "open":
        if w != "w": return None
        end0 = "unit"; CORE = f"(case {CORE} (case fs (\\ w ex _ mt (case {body} unit)) unit))"
        if pos == "inner" or c["left"] == "end": return None
    else:
        if pos == "inner": CORE = open_red("red", CORE)
        u = "unit" if c["left"] == "front" else "(" + chr(92) + " " + ("_ " if c["somev"] == "value" else "_ _ ") + "_ unit)"
        CORE = f"(case {CORE} {E2.replace('unit', u)})"
        if c["left"] == "end" and fr == "null": return None
    if c["left"] == "end" and (c["datum"] == "named" or c["infov"] == "value" or c["info"] != "o" or pos == "early-list" or c["order"] != "datum-range"): return None
    if c["datum"] == "named" and c["dl"] != "b": return None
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
        else: K = of(c["datum"], f"(\\ cre dl {sk}{'_ ' if info == 'straight' else ''}{body})")
        if c["left"] == "end": K = K.replace("cre dl " + sk, "cre dl ", 1)
        S = of(c["some"], K); iv = "" if c["infov"] == "value" or pos == "early-list" or c["left"] == "end" else "_ "
        opt = {"list": "[#tailList D]", "each": f"(case {U('i')} #dropList)"}.get(info, "opt")
        if info == "straight": return f"[O {S}]" if c["left"] == "front" and c["some"] == "o" and c["datum"] == "o" and c["somev"] == "case" and c["infov"] == "case" and pos != "early-list" else None
        if info == "second": return f"(\\ i {iv}[{S} {ox('o', SKIP, 'i')}])" if c["somev"] == "value" else None
        if info == "head": return "HEAD" + S if c["left"] == "front" and c["somev"] == "case" and c["infov"] == "case" and pos != "early-list" else None
        go = f"(case {opt} {S})" if c["somev"] == "case" else f"[{S} [#headList {opt}]]"
        if info == "list": return f"(\\ i (case {U('i')} (\\ _ D {f'({chr(92)} {iv}{go})' if iv else go})))"
        if info == "each": return f"(\\ i {iv}{go})"
        return of(info, f"(\\ own opt {iv}{go})")
    od = c["order"]; inner = rng(CORE) if od == "datum-range" else CORE
    if pos == "datum": inner = open_red("red", inner)
    if c["place"] == "in":          # the datum opened inside the second value (e-left/d-datum-inside.src)
        if fr != "d6" or mp == "list-pair" or c["infov"] != "case" or info not in ("o", "pair", "snd") or c["somev"] != "case" or c["left"] != "front" or c["eqname"] == "yes" or od != "datum-range" or pos == "datum": return None
        V9 = CORE[len(f"(case [(case fs {A} {T}) "):]; j = end_of(V9, 0); V9 = V9[:j]
        if CORE.count(V9) != 1: return None
        S = of(c["some"], of(c["datum"], f"(\\ cre dl nil _ {V9})")); inner = rng(CORE.replace(V9, f"(case opt {S})")); I = of(info, f"(\\ own opt _ {inner})")
    else: I = dat(inner)
    if I is None: return None
    if pos == "early-list": X = open_red("[#headList cr]", f"[{I} (case cr {SKIP})]") if c["infov"] == "case" else None
    else:
        if I[:4] == "HEAD": use = f"(case [#sndPair {U('[#headList more]')}] (\\ own opt (case opt {I[4:]})))"
        else: use = f"(case more {I})" if c["infov"] == "case" else f"[{I} [#headList more]]"
        X = f"(case cr (\\ red (case {U('red')} (\\ tag fs more {use}))))" if pos == "early" else f"(case cr (\\ red more {use}))"
    if X is None or "NO" in X: return None
    if od == "range-datum": X = rng(X)
    TXF = f"(\\ t (case {U('t')} (\\ _ F (\\ cr {X}))))" if tx == "list" else of(tx, f"(\\ ins tx cr {X})")
    p = f"(\\ ctx (case {U('ctx')} (\\ _ CF [{TXF} [#headList CF] [#tailList CF]])))" if c["ctx"] == "list" else of(c["ctx"], TXF)
    if "NO" in p.replace("NONE", ""): return None
    if "[W " in p: p = f"[(\\ W {p}) {WDEF}]"
    if "KN" in p: p = f"[(\\ KN {p}) (\\ p [p p])]"
    OP = {"pair": "(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))", "drop": "(\\ k x (case (case [#unConstrData x] #dropList) k))", "snd": "(\\ k x (case [#sndPair [#unConstrData x]] k))", "all": "(\\ k x (case [#unConstrData x] k))"}[op]
    if "[O " in p: p = f"[(\\ O {p}) {OP}]"
    q = "[(\\ O "
    if c["pairs"] == "yes":
        if op == "all" or "[O [O " not in p: return None
        while (j := p.find("[O [O ")) >= 0: e = end_of(p, j + 3); p = p[:j] + "[OO " + p[j + 6:e - 1] + p[e:]
        cut = p.rindex(") " + OP + "]"); p = q + "[(\\ OO " + p[len(q):cut] + ") (\\ k [O [O k]])]" + p[cut:]
    if c["pairs"] == "eat":
        if any(c[k] != "o" for k in ("some", "datum", "range", "bound")) or c["left"] != "front" or c["somev"] != "case" or op == "all": return None
        for a, b2 in (("[O [O (\\ cre dl nil _ ", "(\\ cre dl _ "), ("[O [O (\\ bnd closed _ g ", "(\\ bnd closed g ")):
            j = p.find(a)
            if j < 0: return None
            e = end_of(p, j + 3); p = p[:j] + "[DE " + b2 + p[j + len(a):e - 1] + p[e:]
        cut = p.rindex(") " + OP + "]"); p = q + "[(\\ DE " + p[len(q):cut] + ") (\\ k [O (\\ y _ [O k y])])]" + p[cut:]
    if c["mkname"] == "yes": p = "[(\\ MK " + p.replace("#mkCons", "MK") + ") #mkCons]"
    n = c["names"]
    if n[:2] == "FO":                                # first field through the opener
        p2 = firsts(p).replace("[O (\\ h _ h) ", "[FF ")
        if p2 == p or op == "all" or not p2.startswith(q): return None
        cut = p2.rindex(") " + OP + "]"); p = q + "[(\\ FF " + p2[len(q):cut] + ") [O (\\ h _ h)]]" + p2[cut:]
        return "[(\\ N " + p.replace(SKIP, "N") + ") " + SKIP + "]" if n == "FON" else p
    if n in ("I", "IN"):          # first field as a number (e-pairs/d6i.src)
        a = f"[#unIData {first(BND)}]"
        if fr != "d6" or c["start"] != "first" or a not in p or op in ("drop", "all") or "[O " not in p: return None
        cut = p.rindex(") " + OP + "]") if p.startswith(q) else -1
        if cut < 0: return None
        nm = "(\\ d8 _ [#unIData d8])"; p = q + "[(\\ I9 " + p[len(q):cut].replace(a, f"[O I9 {BND}]").replace(nm, "I9") + ") " + nm + "]" + p[cut:]
        return "[(\\ N " + p.replace(SKIP, "N") + ") " + SKIP + "]" if n == "IN" else p
    if n in ("F", "FN"):
        p2 = firsts(p)
        if p2 == p: return None
        if n == "F": return f"[(\\ FF {p2}) (\\ y9 (case [#unConstrData y9] {SKIP}))]"
        return f"[(\\ N [(\\ FF {p2.replace(SKIP, 'N')}) (\\ y9 (case [#unConstrData y9] N))]) {SKIP}]"
    if n in ("N", "NH"): p = "[(\\ N " + p.replace(SKIP, "N") + ") " + SKIP + "]"
    if n in ("H", "NH"): p = "[(\\ HH " + p.replace("#headList", "HH") + ") #headList]"
    return p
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
