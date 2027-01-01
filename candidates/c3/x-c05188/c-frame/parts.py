"""The counter from parts. build(choice) gives the program, or None when choices exclude each other.
Names: c context, t transaction, ins its first field, T the other fields, F all its fields, q the context's fields after the transaction, i info, key/V/k/z/l the shared search, n the old number."""
import re
SLOTS = {
 "opener": ["pair", "drop", "snd", "all", "none"],
 "ctx": ["o", "pair", "drop", "snd", "list", "again"],
 "tx": ["o", "pair", "drop", "snd", "list", "late", "each"],
 "who": ["o+o", "o+pair", "o+drop", "o+snd", "pair+o", "pair+pair", "pair+drop", "snd+o", "snd+snd", "snd+drop", "fields+o", "fields+drop", "each+o", "each+drop", "W:o", "W:pair", "W:snd"],
 "ilist": ["tail", "case", "head"],
 "elem": ["o", "pair", "drop", "snd", "list", "twice", "twice-J", "rest-open"],
 "option": ["o", "pair", "drop", "snd", "late", "late-drop", "late-J", "list"],
 "datum": ["first", "J", "head-snd", "pair", "snd"],
 "pick": ["value", "datum", "n", "outs", "error", "ours", "info", "field", "state", "end-number", "list"],
 "map": ["d8", "case8", "tail7", "case7"],
 "outs": ["case", "head-tail", "case-case"],
 "work": ["end", "hit", "number", "list"],
 "V": ["list", "opened"],
 "search": ["named", "twice", "karg"],
 "place": ["in", "out"],
 "eq": ["ka", "ak"],
 "hname": ["no", "yes", "second", "both", "first"],
}
BASE = dict(opener="pair", ctx="o", tx="o", who="W:o", ilist="tail", elem="o", option="o", datum="first", pick="value", map="d8", outs="case", work="end", V="list", search="named", place="in", eq="ka", hname="no")   # best-7721
OLD = dict(BASE, datum="J", pick="datum", work="hit", place="out", eq="ak")                                                                                                                                   # best-7775
d_ = lambda c: c["datum"]
OURMARK = "OURS"
W0_ = lambda c: c["work"]
def build(c):
    op = c["opener"]
    if "drop" == op and (c["who"].startswith("W:o") or c["who"].startswith("o+") or c["datum"] == "J"): return None   # info has tag 1, an inline datum tag 2
    if op == "none" and (("o" in (c["ctx"], c["tx"], c["elem"], c["option"])) or "o" in c["who"].replace("W:", "").split("+") or c["datum"] == "J" or c["elem"] == "twice-J" or c["option"] == "late-J"): return None
    U = lambda x: f"[#unConstrData {x}]"
    def ox(how, K, X):
        return {"o": f"[J {K} {X}]", "pair": f"(case {U(X)} (\\ _ f9 (case f9 {K})))", "drop": f"(case (case {U(X)} #dropList) {K})", "snd": f"(case [#sndPair {U(X)}] {K})"}[how]
    def of(how, K): return f"[J {K}]" if how == "o" else f"(\\ x9 {ox(how, K, 'x9')})"
    if op == "all":
        ox0 = ox; ox = lambda how, K, X: f"[J (\\ _ f8 (case f8 {K})) {X}]" if how == "o" else ox0(how, K, X)
        of = lambda how, K: f"[J (\\ _ f8 (case f8 {K}))]" if how == "o" else f"(\\ x9 {ox(how, K, 'x9')})"
    first = lambda X: f"[J (\\ _ #headList) {X}]" if op == "all" else f"(case {U(X)} (\\ _ #headList))"
    # the transaction's fields
    tx, ctx, P = c["tx"], c["ctx"], c["pick"]
    if tx in ("o", "pair", "drop", "snd", "late"):
        INS = "ins" if tx != "late" else first("t"); L, m = "T", 8
        OUTS = {"case": "(case T (\\ _ #headList))", "head-tail": "[#headList [#tailList T]]", "case-case": "(case T (\\ _ y (case y (\\ h _ h))))"}[c["outs"]]
        M = {"d8": "[#headList [#dropList 8 T]]", "case8": "(case [#dropList 8 T] (\\ h _ h))", "tail7": "[#headList [#dropList 7 [#tailList T]]]", "case7": "[#headList (case T (\\ _ [#dropList 7]))]"}[c["map"]]
    else:
        if c["outs"] != "case" or c["map"] not in ("d8", "case8"): return None
        if tx == "list":
            INS = "[#headList F]"; OUTS = "[#headList [#dropList 2 F]]"; M = {"d8": "[#headList [#dropList 9 F]]", "case8": "(case [#dropList 9 F] (\\ h _ h))"}[c["map"]]
        else:
            INS = first("t"); g = lambda n: f"(case {U('t')} (\\ _ [#dropList {n}]))"; OUTS = f"[#headList {g(2)}]"; M = {"d8": f"[#headList {g(9)}]", "case8": f"(case {g(9)} (\\ h _ h))"}[c["map"]]
    M = f"[#unMapData {M}]"; PICK = f"(case {M} (\\ _ #chooseList))"
    if P == "outs":
        if tx in ("list", "each") or c["outs"] != "case": return None
        OUTS = f"(case [#tailList T] {PICK})"
    OUTS = f"[#unListData {OUTS}]"
    # info: the list that starts with it, and its value
    IL = {"o": "[#tailList q]", "list": "[#dropList 2 C]", "again": f"(case {U('c')} (\\ _ [#dropList 2]))"}.get(ctx, "[#tailList q]")
    I = "(case q (\\ _ #headList))" if ctx not in ("list", "again") else f"[#headList {IL}]"
    if P == "info": I = f"(case {IL} {PICK})"
    def info(fun):     # fun takes info and the [] after it
        if c["ilist"] == "head" or P == "info": return None
        if c["ilist"] == "case":
            if ctx in ("list", "again"): return None
            return f"(case q (\\ _ y (case y {fun})))"
        return f"(case {IL} {fun})"
    byval = c["ilist"] == "head"
    if P == "info" and not byval: return None
    # the shared search. nil: does it skip the [] behind the record it was opened from
    skip = "" if byval else "_ "
    who = c["who"]
    HV = "[(\\ VV " if False else ""
    a_eq = lambda a: f"[#equalsData key {a}]" if c["eq"] == "ka" else f"[#equalsData {a} key]"
    opened, karg = c["V"] == "opened", c["search"] == "karg"
    hit = "[k v]" if opened else "(case V k)"; go = "[z z k]" if karg else "[z z]"
    e = c["elem"]
    if e in ("o", "pair", "drop", "snd"): X = of(e, f"(\\ a (case {a_eq('a')} (\\ _ {go}) {hit}))")
    elif e == "rest-open":
        if W0_(c) == "end": return None
        X = of("o" if op != "none" else "pair", f"(\\ a b (case {a_eq('a')} {go} (case b {hit})))")
    elif e == "list": X = f"(\\ x (case {U('x')} (\\ _ f (case {a_eq('[#headList f]')} {go} [{hit} [#tailList f]]))))"
    elif e == "twice": X = f"(\\ x (case {a_eq(first('x'))} {go} [{hit} (case {U('x')} (\\ _ #tailList))]))"
    else: X = f"(\\ x (case {a_eq(first('x'))} {go} {ox("o", f"(\\ _ r9 [{hit} r9])", "x")}))"
    # the value test and the end of the list
    val = "v" if opened else "[#headList V]"; W0 = c["work"]
    if P == "value":
        if W0 == "end":
            if opened: return None
            val = f"(case V {PICK})"
    NX = "#headList"
    if P == "field": NX = f"(\\ d9 (case d9 {PICK}))"
    if W0 == "end": end = f"(case k (\\ w (case [#equalsData w {val}] error {NX})))"
    elif W0 == "number":      # the end reads the new number out of k, the rest of our output after the value
        if P not in ("end-number", "outs", "error") or d_(c) != "first": return None
        end = f"[#unIData {first(f'(case k {PICK})' if P == 'end-number' else '[#headList k]')}]"
    else: end = "k"
    loop = f"[(\\ z [z z]) (\\ z {'k ' if karg else ''}l (case l {X} {end}))]"
    WB = f"(\\ key V {skip}{'' if karg else 'k '}{loop})" if not opened else f"(\\ key V {skip}(case V (\\ v _ {loop if karg else f'(' + chr(92) + f' k {loop})'})))"
    # our output becomes a search for its address
    OUR = f"(case r {PICK})" if P == "ours" else "[#headList r]"
    vr = byval or P == "ours"
    def ours(how):
        if how == "W": return "[W " + OUR + "]" if vr else "(case r W)"
        return ox(how, "W", OUR) if vr else f"(case r {of(how, 'W')})"
    if P == "ours" and not byval: return None
    if who.startswith("W:"): WDEF = of(who[2:], WB); inf, our = "W", ours("W")
    else:
        a, b = who.split("+"); WDEF = WB; inf = a; our = ours(b)
    if inf == "W": START = f"[W {I}]" if byval else info("W")
    elif inf == "fields":
        k0 = "(\\ _ D [W [#headList D] [#tailList D]])"
        START = f"(case {U(I)} {k0})" if byval else info(f"(\\ i (case {U('i')} {k0}))")
    elif inf == "each":
        if byval: START = f"[(\\ i [W {first('i')} (case {U('i')} #dropList)]) {I}]"
        else: START = info(f"(\\ i [W {first('i')} (case {U('i')} #dropList)])")
    else: START = ox(inf, "W", I) if byval else info(of(inf, "W"))
    if START is None: return None
    # third walk, new number, old number
    if c["search"] == "twice": S = "(case r W)" if our == "(case r W)" else our if e != "rest-open" else OURMARK
    else: S = "S"
    if W0 == "end": D = f"[{S} (\\ _ {'' if opened else '_ '}{S}) {OUTS}]"
    d = c["datum"]; Q = PICK if P == "datum" else "(\\ h _ h)"
    def new(D):
        if d in ("first", "head-snd"):
            if P == "datum": return None
            return first(D) if d == "first" else f"[#headList [#sndPair {U(D)}]]"
        return ox({"J": "o"}.get(d, d), Q, D)
    opt = c["option"]; lead = "n _ " if opt in ("o", "pair", "drop", "snd") else "o " if opt[:4] == "late" else ""
    if opt[:4] == "late":
        if P == "n": N = {"late": f"(case {U('o')} (\\ _ f9 (case f9 {PICK})))", "late-J": f"[J {PICK} o]", "late-drop": f"(case (case {U('o')} #dropList) {PICK})"}[opt]
        else: N = {"late": first("o"), "late-J": "[J (\\ h _ h) o]", "late-drop": f"[#headList (case {U('o')} #dropList)]"}[opt]
    elif opt == "list": N = f"(case N {PICK})" if P == "n" else "[#headList N]"
    else:
        if P == "n": return None
        N = "n"
    if P == "state" and W0 != "hit" or P == "end-number" and W0 != "number" or P == "list" and W0 != "list": return None
    fin = lambda x: f"(case [#subtractInteger [#unIData {x}] [#unIData {N}]] error %s)"
    chk = f"(case [#tailList {M}] error unit)" if P == "error" else "unit"
    if ctx == "again" : chk = chk            # the leftover q is skipped in front
    if W0 == "end":
        y = new(D)
        if y is None: return None
        BODY = fin(y) % chk
    else:
        vv = f"(case V9 {PICK})" if False else None
        if P in ("value", "field"): return None
        ro = e == "rest-open"       # then the hit leaves the value and its rest apart
        pre = f"val {'' if opened else '_ '}" + ("v D9" if ro else "r8")
        test = lambda x: f"(case [#equalsData v val] error {x})" if ro else f"(case r8 (\\ v (case [#equalsData v val] error {x})))"
        head9 = "[#headList D9]"
        if W0 == "number":
            BODY = f"[S (\\ {pre.replace(' D9', '')} {'(case [#equalsData v val] error S)' if ro else test('S')}) {OUTS}]"
            BODY = f"(case [#subtractInteger {BODY} [#unIData {N}]] error {chk})"
        elif W0 == "list":        # the third walk carries the output's fields after the value and gives them back
            LL = f"[S (\\ {pre.replace(' D9', '')} {'(case [#equalsData v val] error S)' if ro else test('S')}) {OUTS}]"
            if P == "datum" and d not in ("J", "pair", "snd"): return None
            y = new(f"(case {LL} {PICK})" if P == "list" else f"[#headList {LL}]")
            if y is None or P in ("state", "end-number"): return None
            BODY = fin(y) % chk
        else:
          if P in ("end-number", "list"): return None
          y = new(f"(case [#equalsData v val] error {head9})" if ro else test("#headList"))
          if y is None: return None
          if P == "state": BODY = f"[S (\\ {pre} (case {M} (\\ _ {fin(y) % 'S'}))) {OUTS}]"
          else: BODY = f"[S (\\ {pre} {fin(y) % f'[S {chk}]'}) {OUTS}]"
    vtail = "" if opened else "_ "
    if c["search"] == "twice": inner = re.sub(r"(?<![\w#])S(?!\w)", lambda _: S, BODY)
    else: inner = f"[(\\ S {BODY}) {OURMARK if e == 'rest-open' else our}]"
    if tx == "late": inner = f"[J (\\ _ T {inner}) t]" if op not in ("none",) else ox("pair", f"(\\ _ T {inner})", "t")
    if e == "rest-open":          # the hit hands over our output itself and a []
        our = {"W": "[W r]" if vr else None}.get("W" if who.startswith("W:") else "", None)
        if our is None or P == "ours": return None
        inner = inner.replace(OURMARK, our); vtail += ""
    body = f"{vtail}r {'_ ' if e == 'rest-open' else ''}_ {inner}"
    if opt == "list": K = f"(\\ y (case {U('y')} (\\ _ N (\\ {body}))))"
    elif opt[:4] == "late": K = f"(\\ o {body})"
    else: K = of(opt, f"(\\ n _ {body})")
    MAIN = f"[{START} {K} [#unListData {INS}]]"
    wrap = lambda b: f"[(\\ W {b}) {WDEF}]"
    needs = "T" if P != "none" else ""
    q = "" if ctx == "list" else "_ " if ctx == "again" else "q "
    if P == "state": MAIN = f"(case {MAIN} error unit)"
    MAIN = wrap(MAIN)
    if c["place"] == "out":
        # W can only go outside when it doesn't use the transaction itself
        MAIN = MAIN[len("[(\\ W "):-len(f") {WDEF}]")]
    head = {"o": "ins T ", "pair": "ins T ", "drop": "ins T ", "snd": "ins T "}.get(tx)
    if head: TXF = of(tx, f"(\\ {head}{q}{MAIN})")
    elif tx == "list": TXF = f"(\\ t (case {U('t')} (\\ _ F {f'({chr(92)} {q}{MAIN})' if q else MAIN})))"
    else: TXF = f"(\\ t {q}{MAIN})"
    if ctx in ("o", "pair", "drop", "snd"): prog = of(ctx, TXF)
    elif ctx == "list": prog = f"(\\ c (case {U('c')} (\\ _ C [{TXF} [#headList C]])))"
    else: prog = f"(\\ c {ox('o' if op != 'none' else 'pair', TXF, 'c')})"
    if c["place"] == "out": prog = f"[(\\ W {prog}) {WDEF}]"
    OP = {"pair": "(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))", "drop": "(\\ k x (case (case [#unConstrData x] #dropList) k))", "snd": "(\\ k x (case [#sndPair [#unConstrData x]] k))", "all": "(\\ k x (case [#unConstrData x] k))"}
    if op != "none": prog = f"[(\\ J {prog}) {OP[op]}]"
    h = c["hname"]
    if h == "first":
        FN = "(\\ y9 (case [#unConstrData y9] (\\ _ #headList)))"
        # name "first field of": replace each (case [#unConstrData X] (\ _ #headList))
        out, i, n, pat = "", 0, 0, "(case [#unConstrData "
        def rep(s):
            j = s.find(pat)
            while j >= 0:
                a = j + len(pat); dep = 0; b = a
                while True:
                    ch = s[b]
                    if ch in "([": dep += 1
                    elif ch in ")]":
                        if dep == 0: break
                        dep -= 1
                    b += 1
                tl = "] (\\ _ #headList))"
                if s[b:b + len(tl)] == tl: return rep(s[:j] + "[FF " + s[a:b] + "]" + s[b + len(tl):])
                j = s.find(pat, j + 1)
            return s
        prog2 = rep(prog)
        if prog2 == prog: return None
        return f"[(\\ FF {prog2}) {FN}]"
    if h in ("second", "both"): prog = "[(\\ h2 " + prog.replace("(\\ _ #headList)", "h2") + ") (\\ _ #headList)]"
    if h in ("yes", "both"): prog = "[(\\ hh " + prog.replace("#headList", "hh") + ") #headList]"
    return prog
