"""Time-lock from parts, the same way as pay.py."""
SLOTS = {
 "order": ["datum-first", "range-first"],
 "ctx": ["drop", "pair", "snd", "twice", "twice-named", "opener"],
 "datum": ["drop", "pair", "snd"],
 "path": ["ggg", "info-written", "option-written"],
 "g": ["b", "case", "named", "branch", "branch-case"],
 "fields": ["c7", "drop0", "c6", "g6"],
 "rest": ["flow", "named", "case"],
 "start": ["gg", "g-written", "case"],
 "opens": ["b", "case"],
 "cmp": ["lt", "le"],
 "loop": ["C", "B", "A", "T", "late"],
 "key": ["data", "bytes-in", "bytes-out"],
 "hname": ["no", "yes", "second", "both"],
}
LOCK = dict(order="datum-first", ctx="drop", datum="drop", path="ggg", g="b", fields="c7", rest="flow", start="gg", opens="b", cmp="lt", loop="C", key="data", hname="no")
LOCKOLD = dict(LOCK, rest="named", loop="A")
import price, pay, uplc
def branch(p):
    """the helper as a branch of case: [g X] becomes (case X g), and (\\ _ g) becomes (\\ _ y (case y g))"""
    def show(x): return x if isinstance(x, str) else "[" + " ".join(map(show, x[1:])) + "]" if x[0] == "APP" else "(" + " ".join(map(show, x)) + ")"
    def go(x):
        if isinstance(x, str): return x
        if x[0] == "APP" and x[1] == "g" and len(x) == 3: return ["case", go(x[2]), "g"]
        if x == ["\\", "_", "g"]: return ["\\", "_", "y", ["case", "y", "g"]]
        return [go(a) for a in x]
    return show(go(uplc.read(uplc.tokens(p))))
def build(kind, c):
    hd = lambda l: f"[#headList {l}]"; hc = lambda l: f"(case {l} (\\ h _ h))"
    g = {"b": "(\\ p [#unConstrData (case p (\\ _ #headList))])", "case": "(\\ p (case p (\\ _ y (case y (\\ h _ [#unConstrData h])))))", "named": "(\\ p (case p (\\ _ y [#unConstrData [#headList y]])))",
         "branch": "(\\ _ y [#unConstrData [#headList y]])", "branch-case": "(\\ _ y (case y (\\ h _ [#unConstrData h])))"}[c["g"]]
    gw = lambda p: f"[#unConstrData (case {p} (\\ _ #headList))]"
    X = c["ctx"]; tx, r = "[#unConstrData tx]", "r"
    if X == "twice": tx, r = "[g [#unConstrData c]]", "(case [#unConstrData c] (\\ _ #tailList))"
    if X == "twice-named": tx, r = "[g cc]", "(case cc (\\ _ #tailList))"
    if X in ("twice", "twice-named"): tx = tx.replace("[g [#unConstrData c]]", "[#unConstrData (case [#unConstrData c] (\\ _ #headList))]") if False else tx
    D = {"ggg": f"[g (case [g {r}] (\\ _ g))]", "info-written": f"[g (case {gw(r)} (\\ _ g))]", "option-written": f"{gw(f'(case [g {r}] (' + chr(92) + ' _ g))')}"}[c["path"]]
    d = lambda body: {"drop": f"(case (case {D} #dropList) {body})", "pair": f"(case {D} (\\ _ z (case z {body})))", "snd": f"(case [#sndPair {D}] {body})"}[c["datum"]]
    F = {"c7": f"(case {tx} (\\ _ [#dropList 7]))", "drop0": f"[#dropList 7 (case {tx} #dropList)]", "c6": f"(case {tx} (\\ _ z (case z (\\ _ [#dropList 6]))))", "g6": f"(case {tx} (\\ _ [#dropList 6]))"}[c["fields"]]
    opened = "[#unConstrData range]" if c["fields"] != "g6" else "[g w]"
    kind_ = {"gg": f"[g [g {opened}]]", "g-written": f"[g {gw(opened)}]", "case": f"[g [g {opened}]]"}[c["start"]]
    S = f"[#unIData (case {kind_} (\\ _ {'y (case y (' + chr(92) + ' h _ h))' if c['start'] == 'case' else '#headList'}))]"
    opens = lambda l: f"[#unIData {hd(l) if c['opens'] == 'b' else hc(l)}]"
    ok = lambda o, k: f"(case [#lessThanInteger {S} {o}] {k})" if c["cmp"] == "lt" else f"(case [#lessThanEqualsInteger {o} {S}] error {k})"
    E = {"data": "[#equalsData x owner]", "bytes-in": "[#equalsByteString [#unBData x] [#unBData owner]]", "bytes-out": "[#equalsByteString [#unBData x] owner]"}[c["key"]]
    def loop(L, hit):
        l = c["loop"]
        if l in ("T", "late"): h1 = "#headList" if hit == "#headList" else hit
        if l == "C": return f"[(\\ s [(case {L} s) s]) (\\ x r s (case {E} [(case r s) s] {hit}))]"
        if l == "B": return f"[(\\ s (case {L} [s s])) (\\ s x r (case {E} (case r [s s]) {hit}))]"
        if l == "A": return f"[(\\ s [s s {L}]) (\\ s l (case l (\\ x r (case {E} [s s r] {hit}))))]"
        if l == "T": return f"[(\\ s [s s {L}]) (\\ s l (case l (\\ x (case {E} [s s] (\\ _ {hit})))))]"
        return f"[(\\ s [(case {L} s) s]) (\\ x r (case {E} (\\ s [(case r s) s]) (\\ _ {hit})))]"
    own = lambda b: b if c["key"] != "bytes-out" else f"[(\\ owner {b}) [#unBData owner]]"
    rest = c["rest"]
    if c["order"] == "datum-first":
        if c["fields"] == "g6":
            if rest != "flow": return None
            L = f"[(\\ w {ok(opens('q'), '[#headList [#dropList 2 w]]')}) {F}]"
        else: L = f"(case {F} " + (f"(\\ range {ok(opens('q'), '#headList')}))" if rest == "flow" else f"(\\ range w {ok(opens('q'), hd('w') if rest == 'named' else hc('w'))}))")
        body = d(f"(\\ owner q {own(loop(f'[#unListData {L}]', 'unit'))})")
    else:
        sig = "[#dropList 2 w]" if c["fields"] == "g6" else "w"
        if rest == "flow":
            if c["opens"] != "b": return None
            Q = d(f"(\\ owner {own(loop(f'[#unListData {hd(sig)}]', '#headList'))})")
        else:
            Q = d(f"(\\ owner q {own(loop(f'[#unListData {hd(sig)}]', hd('q') if rest == 'named' else hc('q')))})")
        t = ok(f"[#unIData {Q}]", "unit")
        body = f"[(\\ w {t}) {F}]" if c["fields"] == "g6" else f"(case {F} (\\ range w {t}))"
    if X == "drop": p = f"(\\ c [(\\ g (case (case [#unConstrData c] #dropList) (\\ tx r {body}))) {g}])"
    elif X == "pair": p = f"(\\ c [(\\ g (case [#unConstrData c] (\\ _ f (case f (\\ tx r {body}))))) {g}])"
    elif X == "snd": p = f"(\\ c [(\\ g (case [#sndPair [#unConstrData c]] (\\ tx r {body}))) {g}])"
    elif X == "twice": p = f"(\\ c [(\\ g {body}) {g}])"
    elif X == "twice-named": p = f"(\\ c [(\\ g cc {body}) {g} [#unConstrData c]])"
    else: p = f"[(\\ g c (case (case [#unConstrData c] #dropList) (\\ tx r {body}))) {g}]"
    p = pay.names(p, c["hname"])
    if c["g"][:6] == "branch": p = branch(p)
    return p
