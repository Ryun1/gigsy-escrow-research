"""needed.py: take each distinction out of ramosn's skeleton and count wrong answers on ledger-VALID contexts only (0 would mean a don't-care)."""
from valid import *
import uplc
B = open("order-0-1736.src").read(); S, _ = suite(2500, 33)
E = "(case [#equalsData [cr p] [cr z]] z)"; LE = "[#lessThanEqualsInteger [#unIData (case [#unConstrData [cr range]] (\\ _ #headList))] [#unIData [#headList dl]]]"
V = [("nothing removed", B, B), ("one lock only", E, "z"), ("staking halves ignored (whole address compared)", E, "(case [#equalsData [u (\\ x _ x) p] [u (\\ x _ x) z]] z)"),
 ("one lock compared by datum instead of credential", E, "(case [#equalsData [u (\\ x y [#headList [#tailList y]]) p] [u (\\ x y [#headList [#tailList y]]) z]] z)"),
 ("refund time", LE, "false"), ("start = deadline is too early", LE, LE.replace("lessThanEquals", "lessThan")),
 ("exactly one award field", "(case fields [find ", "(case fields (\\ w _ [(\\ e [find e w true]) "),
 ("lovelace paid", "(case [funded [lov r]] creator q)", "q"), ("script or key winner", "(case g #headList #listData)", "(case g #headList #headList)"),
 ("signature", "(case sg [find (\\ x x) creator true])", "creator"),
 ("own redeemer tag 1 versus 2", "(case tag [#tailList txr] " + LE + ")", "(case tag [#tailList txr] " + LE + " " + LE + ")")]
for n, a, b in V:
    if a not in B: print(n, ": pattern not found"); continue
    try: f = core.comp(core.named(uplc.parse((B.replace(a, b).replace(" creator q)])])] range)", " creator q)])])]) range)") if "one award" in n else B.replace(a, b))))); d = [(w, r) for r, w in S if core.allowed(f, r) != w]
    except Exception as e: print(n, ": skipped", type(e).__name__, e); continue
    print(f"{n}: {len(d)} wrong of {len(S)}, wrongly accepted {sum(not w for w, _ in d)}")
# are the shared suite's 4 differences for range as the marker on contexts the ledger can make?
raw = []; mk = core.mk; core.mk = lambda x: x; raw = core.marker_cases(); core.mk = mk
f = core.comp(core.named(uplc.parse(B.replace("creator q)", "range q)")))); why = {}
for r in raw:
    c = [mk(x) for x in r]
    if core.allowed(f, c) != core.allowed(core.REAL, c): k = valid(dress(r, random.Random(1))); why[k] = why.get(k, 0) + 1
print("range as marker: differences by ledger rule broken (None = the ledger can make it):", why)
