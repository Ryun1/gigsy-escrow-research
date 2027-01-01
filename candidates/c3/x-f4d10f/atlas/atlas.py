"""atlas.py [JOB..]: prices every way of doing each job on the judge's own machine and prints Markdown tables.
A job has values already in hand (env: name -> term), good cases and bad ones. K is what comes next.
Bits are the expression's own, less what K costs; the same for the run. `net` is 5.5 a bit plus the run. Names in hand cost 12 bits and a step each, as in a program."""
import sys
from tool import *
A, B_, C_ = "581c" + "a1" * 28, "581c" + "b2" * 28, "581c" + "c3" * 28; H32 = "5820" + "77" * 32
def d(h): return f"(data {h})"
def lst(*x): return "9f" + "".join(x) + "ff" if x else "80"
def con(t, *x): return f"{0xd8:02x}{121 + t:02x}" + lst(*x)
def ada(n): return engine.head(0, n).hex()
VAL = "a14040"  # placeholder, replaced below
def value(l, *tok):
    r = [("40", [("40", ada(l))]), *tok]
    return engine.head(5, len(r)).hex() + "".join(p + engine.head(5, len(ts)).hex() + "".join(t + n for t, n in ts) for p, ts in r)
V1 = value(50_000_000); V2 = value(2_000_000, (C_, [("45746f6b656e", "05")])); V3 = value(2_000_000, (B_, [("45746f6b656e", "02")]), (C_, [("45746f6b656e", "05")]))
SELF = con(0, con(1, B_), con(1)); OUT = con(0, con(0, con(0, A), con(1)), V1, con(0), con(1))
TX = con(0, lst("01"), lst(), lst("02"), "03", "a0", lst(), "a0", con(0), lst(A), "a10405", "a0", H32)
JOBS = {}
def job(name, env, ways, good=({},), bad=(), k="unit", note=""): JOBS[name] = (env, good, bad, ways, k, note)
E2 = dict(a=d(A), b=d(A)); D2 = [dict(b=d(B_))]
job("equal or fail, then K (two keys, as Data)", E2, {
 "whole Data": "(case [#equalsData a b] error K)",
 "taken out": "(case [#equalsByteString [#unBData a] [#unBData b]] error K)",
 "xor, count the bits": "(case [#countSetBits [#xorByteString true [#unBData a] [#unBData b]]] K)",
 "not less, both ways": "(case [#lessThanByteString [#unBData a] [#unBData b]] (case [#lessThanByteString [#unBData b] [#unBData a]] K))",
 "ifThenElse, delayed": "(! [#ifThenElse [#equalsData a b] (~ K) (~ error)])",
 "as numbers, subtracted": "(case [#subtractInteger [#byteStringToInteger true [#unBData a]] [#byteStringToInteger true [#unBData b]]] K)",
}, bad=D2)
job("equal or fail, then K (two keys, as bytes)", dict(a=f"(bytes {'a1'*28})", b=f"(bytes {'a1'*28})"), {
 "equalsByteString": "(case [#equalsByteString a b] error K)", "wrap both": "(case [#equalsData [#bData a] [#bData b]] error K)",
 "xor, count the bits": "(case [#countSetBits [#xorByteString true a b]] K)"}, bad=[dict(b=f"(bytes {'b2'*28})")])
N = lambda x, y: dict(a=str(x), b=str(y)); DN = lambda x, y: dict(a=d(ada(x)), b=d(ada(y)))
job("equal or fail, then K (integers in hand)", N(7, 7), {
 "equalsInteger": "(case [#equalsInteger a b] error K)", "difference is 0": "(case [#subtractInteger a b] K)"}, good=[{}, N(2**45, 2**45)], bad=[N(7, 8), N(8, 7), N(9, 7)])
job("equal or fail, then K (integers as Data)", DN(7, 7), {
 "whole Data": "(case [#equalsData a b] error K)", "difference is 0": "(case [#subtractInteger [#unIData a] [#unIData b]] K)", "equalsInteger": "(case [#equalsInteger [#unIData a] [#unIData b]] error K)"}, good=[{}, DN(2**45, 2**45)], bad=[DN(7, 8), DN(8, 7), DN(9, 7)])
job("b is exactly a + 1 or fail, then K (integers as Data)", DN(7, 8), {
 "difference is 1": "(case [#subtractInteger [#unIData b] [#unIData a]] error K)",
 "build a + 1": "(case [#equalsData b [#iData [#addInteger 1 [#unIData a]]]] error K)",
 "add, equalsInteger": "(case [#equalsInteger [#unIData b] [#addInteger 1 [#unIData a]]] error K)"}, good=[{}, DN(0, 1), DN(2**45, 2**45 + 1)], bad=[DN(7, 7), DN(8, 7), DN(7, 9)])
job("an output's datum o is an inline integer, a + 1, or fail, then K", dict(o=d(con(2, "08")), a=d("07")), {
 "take it out, difference is 1": "(case [#subtractInteger [#unIData (case [#unConstrData o] (\\ _ #headList))] [#unIData a]] error K)",
 "build the whole datum": "(case [#equalsData o [#constrData 2 [#mkCons [#iData [#addInteger 1 [#unIData a]]] nil]]] error K)"},
 bad=[dict(o=d(con(2, "07"))), dict(o=d(con(2, "09"))), dict(o=d(con(0))), dict(o=d(con(1, H32))), dict(o=d(con(2, H32)))])
job("integer a at least b or fail, then K (as Data)", DN(9, 7), {
 "a < b must be false": "(case [#lessThanInteger [#unIData a] [#unIData b]] K)", "b <= a": "(case [#lessThanEqualsInteger [#unIData b] [#unIData a]] error K)"}, good=[{}, DN(7, 7)], bad=[DN(6, 7)])
job("a is under b, both ways of saying it, loop on yes", dict(a="3", b="7"), {
 "b <= a must be false": "(case [#lessThanEqualsInteger b a] K)", "a < b": "(case [#lessThanInteger a b] error K)"}, bad=[N(7, 7), N(8, 7)])
PAIR = lambda t, *f: dict(x=d(con(t, *f)))
job("a tag is 0 or fail, then K (tag in hand)", dict(t="0"), {
 "one branch": "(case t K)", "equalsInteger": "(case [#equalsInteger t 0] error K)"}, bad=[dict(t="1"), dict(t="2")])
job("a tag is 1 or fail, then K (tag in hand)", dict(t="1"), {
 "second branch": "(case t error K)", "equalsInteger": "(case [#equalsInteger t 1] error K)"}, bad=[dict(t="0"), dict(t="2")])
job("x is a tag-0 record or fail; its fields go to K", PAIR(0, "07"), {
 "tag, then the fields to a branch": "(case [#unConstrData x] (\\ t (case t (\\ f K))))", "both named": "(case [#unConstrData x] (\\ t f (case t K)))"}, bad=[PAIR(1, "07")])
job("x is exactly constr 1 [] or fail, then K", PAIR(1), {
 "whole, a constant": "(case [#equalsData x (data d87a80)] error K)", "whole, built": "(case [#equalsData x [#constrData 1 nil]] error K)",
 "tag, then fields": "(case [#unConstrData x] (\\ t f (case t error (case f error K))))"}, bad=[PAIR(0), PAIR(1, "07"), PAIR(2)])
L = lambda *x: dict(l="[#unListData (data " + lst(*x) + ")]")
job("a list is empty or fail, then K", L(), {
 "second branch": "(case l error K)", "nullList": "(case [#nullList l] error K)", "length of the array": "(case [#lengthOfArray [#listToArray l]] K)"}, bad=[L("01"), L("01", "02")])
job("a list has exactly one element or fail, then K", L("01"), {
 "tail is empty": "(case [#tailList l] error K)", "opened": "(case l (\\ _ t (case t error K)))", "partial nullList": "(case (case l (\\ _ #nullList)) error K)",
 "drop 1 (an empty list passes)": "(case [#dropList 1 l] error K)"}, bad=[L(), L("01", "02")])
job("exactly one element x or fail, and x goes to K", L("01"), {
 "opened, tail in a case": "(case l (\\ x t (case t error [(\\ _ K) x])))", "chooseList waits": "(case l (\\ x t (case t error (! [(\\ _ (~ K)) x]))))"}, bad=[L(), L("01", "02")])
for n in range(10):
    ln = L(*[f"{i:02x}" for i in range(10)], "0a", "0b")
    w = {"drop, head": f"[#headList [#dropList {n} l]]", "array": f"[#indexArray [#listToArray l] {n}]"}
    if n == 0: w = {"headList": "[#headList l]", "opened": "(case l (\\ x _ x))", **w}
    if n: w["cases, then head"] = "(case l (\\ _ " + "t (case t (\\ _ " * (n - 1) + "#headList" + "))" * n
    if n > 1: w["case on a drop"] = f"(case [#dropList {n-1} l] (\\ _ #headList))"
    if n: w["tails, head"] = "[#headList " + "[#tailList " * n + "l" + "]" * (n + 1)
    job(f"element {n} of a list (12 long)", ln, w, k=None)
TXE = dict(x=d(TX))
job("fields 2 and 9 of a 12-field record, both to K", TXE, {
 "drop 2, name, drop 6": "(case (case [#unConstrData x] (\\ _ [#dropList 2])) (\\ o r [(\\ m [(\\ _ K) o]) [#headList [#dropList 6 r]]]))",
 "array, asked twice": "[(\\ f [(\\ m [(\\ _ K) [f 2]]) [f 9]]) (case [#unConstrData x] (\\ _ l [#indexArray [#listToArray l]]))]",
 "array, sndPair": "[(\\ f [(\\ m [(\\ _ K) [f 2]]) [f 9]]) [#indexArray [#listToArray [#sndPair [#unConstrData x]]]]]"})
for t, n, k_ in [(0, 0, 4), (0, 1, 4), (1, 0, 2), (1, 1, 2), (0, 2, 4), (0, 3, 4), (2, 0, 1)]:
    x = PAIR(t, *[f"{i:02x}" for i in range(k_)])
    w = {"pair opened by a case": "(case [#unConstrData x] (\\ _ #headList))" if n == 0 else f"(case (case [#unConstrData x] (\\ _ #tailList)) (\\ x _ x))" if n == 1 else f"[#headList (case [#unConstrData x] (\\ _ [#dropList {n}]))]",
         "sndPair": f"[#headList {'[#tailList ' * n}[#sndPair [#unConstrData x]]{']' * n}]"}
    if t == n: w["the tag is what's dropped"] = "[#headList (case [#unConstrData x] #dropList)]"
    if n == 1: w["two cases"] = "(case (case [#unConstrData x] (\\ _ f f)) (\\ _ #headList))"; w["tail, head"] = "[#headList (case [#unConstrData x] (\\ _ #tailList))]"
    if n == 1: w["list opened inside"] = "(case [#unConstrData x] (\\ _ f (case f (\\ _ #headList))))"
    if n == t + 1: w["drop the tag, second by a case"] = "(case (case [#unConstrData x] #dropList) (\\ _ #headList))"
    if n == 2: w["drop 1, second by a case"] = "(case (case [#unConstrData x] (\\ _ [#dropList 1])) (\\ _ #headList))"
    if n: w["array"] = f"[#indexArray [#listToArray [#sndPair [#unConstrData x]]] {n}]"
    job(f"field {n} of a tag-{t} record of {k_} fields", x, w, k=None)
job("all fields of a record to K as (head, tail)", PAIR(0, "01", "02"), {
 "the tag is what's dropped (tag 0 only)": "(case (case [#unConstrData x] #dropList) (\\ a r K))", "sndPair": "(case [#sndPair [#unConstrData x]] (\\ a r K))", "nested": "(case [#unConstrData x] (\\ _ f (case f (\\ a r K))))",
 "a helper `op` (its own 98 bits aside)": "[op (\\ a r K) x]"}, good=[dict(op="(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))")])
SG = lambda *x: dict(l="[#unListData (data " + lst(*x) + ")]")
m = dict(k=d(A))
job("key k is in list l or fail, then K", {**m, **SG(A)}, {
 "BLOCKS: rest to the call": "[(\\ s [s s l]) (\\ s l (case l (\\ x (case [#equalsData x k] [s s] (\\ _ K)))))]",
 "rest named, unit": "[(\\ s [s s l]) (\\ s l (case l (\\ x r (case [#equalsData x k] [s s r] K))))]",
 "loop is the list's branch": "(case l [(\\ s [s s]) (\\ s x (case [#equalsData x k] (\\ t (case t [s s])) (\\ _ K)))])",
 "loop is the branch, rest named": "(case l [(\\ s [s s]) (\\ s x t (case [#equalsData x k] (case t [s s]) K))])",
 "two answers, then a case": "(case [(\\ s [s s l]) (\\ s l (case l (\\ x (case [#equalsData x k] [s s] (\\ _ true))) false))] error K)"},
 good=[SG(A), SG(A, B_), SG(B_, A), SG(B_, C_, A)], bad=[SG(), SG(B_), SG(B_, C_)])
job("the same, on a list still as Data", {**m, "l": d(lst(A))}, {
 "BLOCKS": "[(\\ s [s s [#unListData l]]) (\\ s l (case l (\\ x (case [#equalsData x k] [s s] (\\ _ K)))))]"},
 good=[dict(l=d(lst(A))), dict(l=d(lst(A, B_))), dict(l=d(lst(B_, A)))], bad=[dict(l=d(lst(B_)))])
two = dict(l="[#unListData (data " + lst(A, B_) + ")]", a=d(A), b=d(B_), c=d(C_))
S3 = lambda *x: dict(l="[#unListData (data " + lst(*x) + ")]")
job("two of a, b, c are in list l or fail, then K", two, {
 "one pass, what's next waits": "[(\\ s [s s [s s (\\ _ K)] l]) (\\ s n l (case l (\\ x (case [(\\ q (case [q a] (case [q b] [q c] true) true)) [#equalsData x]] [s s n] n))))]",
 "a search that hands back the rest, run twice (K is unit)": "[(\\ f [(\\ _ K) (case (case l f) f)]) [(\\ s [s s]) (\\ s x t [(\\ q (case [q a] (case [q b] (case [q c] (case t [s s]) t) t) t)) [#equalsData x]])]]",
 "count, subtract": "(case [#lessThanInteger [(\\ s [s s l]) (\\ s l (case l (\\ x r (case [(\\ q (case [q a] (case [q b] [q c] true) true)) [#equalsData x]] [s s r] [#addInteger 1 [s s r]])) 0))] 2] K)",
 "a Value of the three, looked up": "[(\\ v (case [#lessThanInteger [(\\ s [s s l]) (\\ s l (case l (\\ x r [#addInteger [#lookupCoin [#unBData x] $ v] [s s r]]) 0))] 2] K)) [#insertCoin [#unBData a] $ 1 [#insertCoin [#unBData b] $ 1 [#insertCoin [#unBData c] $ 1 [#unValueData (data a0)]]]]]"},
 good=[S3(A, B_), S3(B_, C_), S3(A, C_), S3(A, B_, C_)], bad=[S3(A), S3(), S3("581c" + "d4" * 28, A)])
AD = lambda v, n: dict(v=d(v), n=d(ada(n)))
job("ADA in a value at least n or fail, then K (both as Data)", AD(V1, 50_000_000), {
 "lookupCoin": "(case [#lessThanInteger [#lookupCoin $ $ [#unValueData v]] [#unIData n]] K)",
 "first of the map, twice": "(case [#lessThanInteger (case [#headList (case [#headList [#unMapData v]] (\\ _ #unMapData))] (\\ _ #unIData)) [#unIData n]] K)",
 "cases all the way": "(case [#unMapData v] (\\ p _ (case p (\\ _ m (case [#unMapData m] (\\ q _ (case q (\\ _ i (case [#lessThanInteger [#unIData i] [#unIData n]] K)))))))))",
 "valueContains": "(case [#valueContains [#unValueData v] [#insertCoin $ $ [#unIData n] [#unValueData (data a0)]]] error K)"},
 good=[{}, AD(V2, 2_000_000), AD(V3, 1)], bad=[AD(V1, 50_000_001), AD(V3, 2_000_001)])
TK = lambda v, n: dict(v=d(v), n=d(ada(n)))
job("token (p, t) in a value at least n or fail, then K (all as Data)", {**TK(V2, 5), "p": d(C_), "t": d("45746f6b656e")}, {
 "lookupCoin": "(case [#lessThanInteger [#lookupCoin [#unBData p] [#unBData t] [#unValueData v]] [#unIData n]] K)",
 "valueContains, amount written in": "(case [(\\ w [#valueContains w [#insertCoin [#unBData p] [#unBData t] [#unIData n] w]]) [#unValueData v]] error K)",
 "valueContains, a value of one": "(case [#valueContains [#unValueData v] [#insertCoin [#unBData p] [#unBData t] [#unIData n] [#unValueData (data a0)]]] error K)",
 "built as Data": "(case [#valueContains [#unValueData v] [#unValueData [#mapData [#mkCons [#mkPairData p [#mapData [#mkCons [#mkPairData t n] [#mkNilPairData unit]]]] [#mkNilPairData unit]]]]] error K)"},
 good=[{}, TK(V2, 4), TK(V3, 5)], bad=[TK(V2, 6), TK(V1, 1)])
job("two values are the same or fail, then K", dict(v=d(V1), w=d(V1)), {
 "whole Data": "(case [#equalsData v w] error K)", "contains, both ways": "[(\\ a b (case [#valueContains a b] error (case [#valueContains b a] error K))) [#unValueData v] [#unValueData w]]"},
 bad=[dict(w=d(V2)), dict(w=d(value(1)))])
job("two equalities, a = b and c = e, or fail, then K (keys as Data)", {**E2, "c": d(C_), "e": d(C_)}, {
 "one after the other": "(case [#equalsData a b] error (case [#equalsData c e] error K))",
 "lists of two": "(case [#equalsData [#listData [#mkCons a [#mkCons c nil]]] [#listData [#mkCons b [#mkCons e nil]]]] error K)",
 "bytes joined": "(case [#equalsByteString [#appendByteString [#unBData a] [#unBData c]] [#appendByteString [#unBData b] [#unBData e]]] error K)"},
 bad=[dict(b=d(B_)), dict(e=d(B_))])
job("a = b and list [c, e] is two fields in hand (f), or fail, then K", {**E2, "f": "[#unListData (data " + lst(A, C_) + ")]", "c": d(C_)}, {
 "fields opened": "(case f (\\ h t (case [#equalsData h a] error (case [#equalsData [#headList t] c] error K))))",
 "one whole list": "(case [#equalsData [#listData f] [#listData [#mkCons a [#mkCons c nil]]]] error K)"},
 bad=[dict(a=d(B_)), dict(c=d(B_))])
job("exactly one of l's elements is k, the rest are ignored, or fail", {**m, **SG(A)}, {
 "two loops": "[(\\ y [y y l]) (\\ y l (case l (\\ x (case [#equalsData x k] [y y] [(\\ y [y y]) (\\ y l (case l (\\ x (case [#equalsData x k] [y y])) K))]))))]",
 "one loop, true and false": "(case [(\\ y [y y l]) (\\ y l (case l (\\ x r (case [#equalsData x k] [y y r] (case [y y r] true))) false))] error K)",
 "one loop, the rest first, a wrong ending answers for itself (K is unit)": "(case l [(\\ y [y y]) (\\ y x t [(\\ r (case [#equalsData x k] r (case r error K))) (case t [y y] nil)])])",
 "one loop, a wrong ending answers for itself (K is unit)": "[(\\ y [y y l]) (\\ y l (case l (\\ x r (case [#equalsData x k] [y y r] (case [y y r] error K))) nil))]"},
 good=[SG(A), SG(A, B_), SG(B_, A, C_)], bad=[SG(), SG(B_), SG(A, A), SG(A, B_, A), SG(A, A, A)])
INFO = con(1, con(0, H32, "00"), con(0, A)); RI = dict(r="[#unListData (data " + lst("00", INFO) + ")]")
job("the datum, from r = [redeemer, purpose] (spend only)", RI, {
 "drop the purpose's tag, then the option's field": "(case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))",
 "helper `sec` (64 bits aside)": "(case (case [sec r] (\\ _ sec)) (\\ _ #headList))",
 "tails and heads": "[#headList [#sndPair [#unConstrData [#headList [#tailList [#sndPair [#unConstrData [#headList [#tailList r]]]]]]]]]"}, good=[dict(sec="(\\ p [#unConstrData (case p (\\ _ #headList))])")], k=None)
job("skip a list's first element, then the next and the rest to K", L("01", "02", "03", "04"), {
 "tailList, then a case": "(case [#tailList l] (\\ a r K))", "two cases": "(case l (\\ _ u (case u (\\ a r K))))", "dropList 1": "(case [#dropList 1 l] (\\ a r K))"})
job("the first element of l that is k; hand back what follows it", {**m, **SG(B_, A, C_)}, {
 "loop is the branch, a hit gives the rest": "(case l [(\\ s [s s]) (\\ s x t (case [#equalsData x k] (case t [s s]) t))])",
 "loop takes the list": "[(\\ s [s s l]) (\\ s l (case l (\\ x t (case [#equalsData x k] [s s t] t))))]"}, k=None)
job("two of three (keys in list n), are in list l, or fail (K is unit)", {**two, "n": "[#unListData (data " + lst(A, B_, C_) + ")]"}, {
 "keys as an inner loop, hit hands back the rest, run twice": "[(\\ f [(\\ _ K) (case (case l [f f]) [f f])]) (\\ s x t (case n [(\\ z [z z]) (\\ z k u (case [#equalsData x k] (case u [z z] (case t [s s])) t))]))]",
 "keys named, run twice": "(case n (\\ a r (case r (\\ b q [(\\ f [(\\ _ K) (case (case l [f f]) [f f])]) (\\ s x t [(\\ q_ (case [q_ a] (case [q_ b] (case [q_ [#headList q]] (case t [s s]) t) t) t)) [#equalsData x]])]))))"},
 good=[S3(A, B_), S3(B_, C_), S3(A, C_), S3(A, B_, C_)], bad=[S3(A), S3(), S3("581c" + "d4" * 28, A)])
OPS = dict(op="(\\ k x (case (case [#unConstrData x] #dropList) k))", j="(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))")
job("datum {a, b} from the purpose x, a and b's rest to K", {**OPS, "x": d(con(1, con(0, H32, "00"), con(0, con(0, A, "07"))))}, {
 "op three deep, op drops the tag (82 bits aside)": "[op [op [op (\\ a r _ _ K)]] x]",
 "op twice, the purpose opened in place": "[op [op (\\ a r _ K)] [#headList (case [#unConstrData x] #dropList)]]",
 "j, which keeps every field (87 bits aside)": "[j (\\ _ s (case s [j [j (\\ a r _ _ K)]])) x]",
 "all in place": "(case (case [#unConstrData (case [#unConstrData [#headList (case [#unConstrData x] #dropList)]] (\\ _ #headList))] #dropList) (\\ a r K))"})
job("check a list's head, then take the second", {"l": "[#unListData (data " + lst(A, "07", "08") + ")]", "k": d(A)}, {
 "check inside, headList waits": "(case l (\\ h (case [#equalsData h k] error #headList)))",
 "both named": "(case l (\\ h t (case [#equalsData h k] error [#headList t])))"}, k=None)
def main(want):
    todo, meta = [], []
    for name, (env, good, bad, ways, k, note) in JOBS.items():
        if want and not any(w in name for w in want): continue
        base = {**env, **good[0]}; names = list(base)
        def prog(body, e): return f"(\\ ctx [(\\ {' '.join(names)} {body}) {' '.join({**base, **e}[n] for n in names)}])"
        for way, src in ways.items():
            body = re.sub(r"\bK\b", k or "unit", src); t0 = len(uplc.tokens(src))
            b = uplc.bits(uplc.parse(f"(\\ {' '.join(names)} {body})"), 0) - 4 * len(names) - (uplc.bits(uplc.parse("unit"), 0) if k else 0)
            i = len(todo)
            for e in good: todo += [dict(hex=hexof(prog(body, e)), args=["00"]), dict(hex=hexof(prog("unit", e)), args=["00"])]
            j = len(todo)
            for e in bad: todo.append(dict(hex=hexof(prog(body, e)), args=["00"]))
            meta.append((name, way, src, b, i, j, len(good), len(bad), bool(k), note))
    r = vm(todo); rows = {}
    for name, way, src, b, i, j, g, n, k, note in meta:
        good_ = r[i:i + 2 * g:2]; base_ = r[i + 1:i + 2 * g:2]
        ok = all(x["ok"] if k else str(x["why"]).startswith("Invalid return value") for x in good_) and not any(x["ok"] for x in r[j:j + n])
        run = sum(price(x) - price(y) for x, y in zip(good_, base_)) / g + (0 if k else 100 * .0577 + 16000 * .0000721)
        rows.setdefault(name, []).append((5.5 * b + run, way, b, run, ok, src, None if k else good_[0]["why"][-30:]))
    for name, x in rows.items():
        x.sort(key=lambda z: (not z[4], z[0])); print(f"\n**{name}**\n\n| Net | Bits | Run | Way | Term |\n|---|---|---|---|---|")
        for net, way, b, run, ok, src, v in x: print(f"| {net:.0f}{'' if ok else ' WRONG'} | {b} | {run:.0f} | {way} | `{src}` |" + (f" {v}" if v and '-v' in sys.argv else ""))
import re
if __name__ == "__main__": main([a for a in sys.argv[1:] if a != "-v"])
