"""mutants.py: every one-node change of the target (another variable, another builtin, a flipped or changed constant, a dropped argument, a lost or swapped branch),
against attack.py's ledger-possible contexts. A mutant that still lets a plain award and a plain refund through is a real test of the harness. Survivors are printed: each is either
the same program on every ledger-possible transaction, or something the harness can't see."""
import sys, time
sys.argv = sys.argv[:1]
from attack import *
term = uplc.parse(TARGET.read_text()); SAME = [("unIData", "unBData"), ("unIData", "unListData"), ("unListData", "unMapData"), ("lessThanEqualsInteger", "lessThanInteger"), ("lessThanEqualsInteger", "equalsInteger"), ("headList", "tailList"), ("mkCons", "constrData"), ("unMapData", "unListData")]
def vary(t, depth):
    """every one-node change of t"""
    k = t[0]
    if k == "var":
        for i in range(depth):
            if i != t[1]: yield f"variable {t[1]} -> {i}", ("var", i, "v")
    elif k == "builtin":
        for a, b in SAME:
            if t[1] == a: yield f"{a} -> {b}", ("builtin", b)
    elif k == "con":
        y, v = t[1], t[2]
        if y == "bool": yield "bool flipped", ("con", y, not v)
        elif y == "int":
            for d in (-1, 1): yield f"{v} -> {v + d}", ("con", y, v + d)
        elif y == "data":
            for x in ("80", "81d87980", "82d87a80d87a80", "82d87980d87980", "83d87980d87a80d87a80"): yield f"constant {x}", ("con", y, x if isinstance(v, str) else bytes.fromhex(x))
    if k in ("lam", "delay"):
        for n, x in vary(t[1], depth + (k == "lam")): yield n, (k, x, *t[2:])
    elif k == "force":
        for n, x in vary(t[1], depth): yield n, (k, x)
    elif k == "app":
        yield "argument dropped", t[1]; yield "function dropped", t[2]
        for n, x in vary(t[1], depth): yield n, (k, x, t[2])
        for n, x in vary(t[2], depth): yield n, (k, t[1], x)
    elif k in ("case", "constr"):
        if k == "constr":
            for d in (0, 2): yield f"constr {d}", (k, d, t[2])
        else:
            for n, x in vary(t[1], depth): yield n, (k, x, t[2])
            if len(t[2]) == 2: yield "branches swapped", (k, t[1], t[2][::-1]); yield "second branch lost", (k, t[1], t[2][:1])
            if len(t[2]) == 1: yield "branch copied into a second", (k, t[1], t[2] * 2)
        for i, b in enumerate(t[2]):
            for n, x in vary(b, depth): yield f"{n} in branch {i}" if "branch" not in n else n, (k, t[1], [*t[2][:i], x, *t[2][i + 1:]])
t0 = time.time(); K = [(f, c) for f, c, p, _ in corpus() if p]; rnd.seed(5); rnd.shuffle(K); cap = collections.Counter()
def few(f): cap[f] += 1; return cap[f] <= 3000      # at most 3,000 of each family, so a survivor costs seconds
K = [x for x in K if few(x[0])]; print(len(K), "contexts", dict(cap), flush=True)
ref_ = engine.Program(REF); want = [ans(ref_, c) is not None for _, c in K]; order = list(range(len(K)))
Wq = addr(key(Q), stakes[1]); good = [ctx(C(0, Wq), outs=[out(Wq, V0)]), ctx(C(1))]; assert all(ans(ref_, g) for g in good)
# ---------- holes made by hand: each drops one check and still lets a plain award or a plain refund through
src = TARGET.read_text(); NIL = "[#unListData (data 80)]"
OKLAM = "[#lessThanInteger [#unIData [#headList dl]]]"
SIG = "(case g [W [#equalsData cre]])"; ANY = "(case g [W (\\ q true)])"; ONE = "#tailList))"; BUILT = "[#mkCons [#constrData kt ex] closed]"
TIME = "(\\ _ [#unIData (case [#unConstrData bnd] (\\ _ #headList))])"
HAND = {"a script can win (both tags from the redeemer)": [("[#constrData kt [#mkCons w", "[#constrData tag [#mkCons w"), ("[#constrData kt ex]", "[#constrData tag ex]")],
 "leftover redeemer fields not checked on an award": [("[#constrData kt ex]", f"[#constrData kt {NIL}]")],
 "award with other redeemers in the transaction": [(ONE, f"(\\ x (case x (\\ _ _ {NIL})))))")],
 "award allowed with at most two redeemers": [(ONE, "(\\ x (case x (\\ _ r (case r (\\ _ q q) r))))))")],
 "the poster can win": [("[#equalsData cre (case", "[#equalsData own (case")],
 "any winner key passes, the poster's own only is refused by the whole credential": [("[#equalsData cre (case", "[#equalsData w (case")],
 "the first input's value is taken for ours": [("[#equalsData r own]", "[#equalsData r r]")],
 "anyone can sign": [(SIG, ANY)],
 "nobody need sign an award": [(SIG, f"(case tag {ANY} {SIG})")],
 "nobody need sign a refund": [(SIG, f"(case tag {SIG} {ANY})")],
 "only the first signer is looked at": [("[W [#equalsData cre]]", "(\\ q (case [#equalsData cre [#headList [#unListData q]]] error #headList))")],
 "refund at the deadline itself": [("#lessThanInteger", "#lessThanEqualsInteger")],
 "tag 2 also refunds": [(TIME, TIME + " " + TIME)],
 "a refund with leftover fields": [(OKLAM + ")", OKLAM + ")")], 
 "refund before the deadline": [("[#lessThanInteger [#unIData [#headList dl]]]", "[#lessThanInteger 0]")],
 "refund with no start time": [("(case [#unConstrData bnd] (\\ _ #headList))", "(case [#unConstrData bnd] (\\ k f (case f (\\ a b a) (case [#unConstrData _] (\\ _ x (case [#unConstrData [#headList x]] (\\ _ #headList)))))))")],
 "award without the payment": [("[W [#equalsData [#constrData kt [#mkCons w", "[W [(\\ a b true) [#constrData kt [#mkCons w")],
 "the payment's value is not compared (taken from the first output)": [("[O (\\ _ #headList) [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]", "[O (\\ _ #headList) (case tx (\\ _ r [#headList [#unListData [#headList r]]]))]")],
 "a wallet's staking part ignored: any payment with the winner's credential": [("[W [#equalsData [#constrData kt [#mkCons w", "[W [#equalsData [#constrData kt [#mkCons [#headList [#unConstrData_]]")]}
del HAND["a wallet's staking part ignored: any payment with the winner's credential"]
i_ = src.index("(case fs (\\ w ex"); j_ = src.index(OKLAM); HAND["a refund with leftover fields"] = [(src[i_:j_ + len(OKLAM) + 1], "(case tag " + src[i_:j_] + "error) " + OKLAM + ")")]
for name, ch in HAND.items():
    s = src
    for a, b in ch: assert s.count(a) == 1, (name, a, s.count(a)); s = s.replace(a, b)
    p = program(s); bad = collections.Counter(); ok = [ans(p, g) is not None for g in good]
    for (f, c), w in zip(K, want):
        if (ans(p, c) not in (None, -1)) != w: bad[f, "theirs refuses" if not w else "theirs accepts"] += 1
    print("by hand:", name, "| plain award, refund:", ok, "|", "CAUGHT" if any(k[1] == "theirs refuses" for k in bad) else "MISSED", dict(bad), flush=True)
seen = set(); n = dead = trivial = 0; killers = collections.Counter(); left = []; front = []
for name, m in vary(term, 0):
    try: p = program(m); hx = uplc.encode(m) if False else repr(m)
    except Exception: continue
    if hx in seen: continue
    seen.add(hx); n += 1
    def verdict(c):
        r = ans(p, c); return r not in (None, -1) if r != -1 else None
    try:
        if not all(verdict(g) for g in good): trivial += 1; continue
    except Exception: trivial += 1; continue
    hit = None
    for i in front + order:
        if verdict(K[i][1]) != want[i]: hit = i; break
    if hit is None: left.append((name, m)); print("SURVIVES:", name, "|", " ".join(repr(m).split())[:0], n, flush=True); continue
    dead += 1; print('caught:', name, 'by', K[hit][0], 'theirs', want[hit]); killers[K[hit][0]] += 1
    if hit in front: front.remove(hit)
    front.insert(0, hit); front = front[:60]
print(f"{n} mutants: {trivial} already refuse a plain award or refund, {dead} caught, {len(left)} survive {time.time() - t0:.0f}s; caught by", dict(killers))
def show(t, names=(), c=[0]):
    k = t[0]
    if k == "var": return names[-1 - t[1]] if t[1] < len(names) else f"?{t[1]}"
    if k == "lam": x = f"v{len(names)}"; return f"(\\{x} {show(t[1], names + (x,))})"
    if k == "app": return f"[{show(t[1], names)} {show(t[2], names)}]"
    if k == "force": return show(t[1], names)
    if k == "builtin": return "#" + t[1]
    if k == "case": return f"(case {show(t[1], names)} {' '.join(show(b, names) for b in t[2])})"
    if k == "constr": return f"(constr {t[1]} {' '.join(show(b, names) for b in t[2])})"
    return str(t[2]) if k == "con" else k
import difflib
a = show(term).replace("(", " (").replace("[", " [").split()
print("the target:", show(term))
for name, m in left:
    b = show(m).replace("(", " (").replace("[", " [").split(); print("---", name); [print("    ", o, " ".join(a[max(0, i - 3):j + 2]), " => ", " ".join(b[max(0, k - 3):l + 2])) for o, i, j, k, l in difflib.SequenceMatcher(None, a, b, False).get_opcodes() if o != "equal"]
