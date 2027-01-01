"""frag.py: outside idioms for one job, on the judge's machine. net = 5.5 a bit + run, less what K (unit) costs. good inputs must pass, bad ones fail."""
from run import *
k1, k2, k3 = ("a1" * 28, "b2" * 28, "c3" * 28); by = lambda h: f"(bytes {h})"; d = lambda h: f"(data {h})"; lst = lambda *x: "[#unListData (data 9f" + "".join("581c" + x_ for x_ in x) + "ff)]"
val = lambda *p: "(data " + format(0xa0 + len(p), "02x") + "".join(f"{a}{b}" for a, b in p) + ")"
ADA = lambda n: ("40", "a140" + n); TOK = lambda p, n: ("581c" + p, "a14161" + n)
E = "(raw 13 0)"
J = []
def job(title, names, good, bad, ways): J.append((title, names, good, bad, ways))
job("a >= b (ints in hand)", "a b", [("7", "7"), ("900", "7")], [("6", "7")], {
 "ours: one branch": "(case [#lessThanInteger a b] unit)",
 "integerToByteString refuses a negative (Midgard's size check)": "[(\\ _ unit) [#integerToByteString true 0 [#subtractInteger a b]]]",
 "replicateByte refuses a negative (WRONG over 8192)": "[(\\ _ unit) [#replicateByte [#subtractInteger a b] 0]]",
 "insertCoin + valueContains on an empty Value": f"(case [#valueContains [#insertCoin $ $ a {E}] [#insertCoin $ $ b {E}]] error unit)"})
job("bytes equal", "a b", [(by(k1), by(k1))], [(by(k1), by(k2)), (by(k2), by(k1))], {
 "ours: equalsByteString": "(case [#equalsByteString a b] error unit)",
 "xor, first set bit is -1 (Plutus NQueens benchmark)": "(case [#addInteger 1 [#findFirstSetBit [#xorByteString true a b]]] unit)",
 "xor, count the bits (CIP-123 Hamming distance)": "(case [#countSetBits [#xorByteString true a b]] unit)",
 "lookupCoin in a one-key Value": f"(case [#lookupCoin a $ [#insertCoin b $ 1 {E}]] error unit)"})
job("Data keys: a is one of b, c", "a b c", [(d("581c" + k1), d("581c" + k1), d("581c" + k2)), (d("581c" + k2), d("581c" + k1), d("581c" + k2))], [(d("581c" + k3), d("581c" + k1), d("581c" + k2))], {
 "ours: one after the other": "(case [#equalsData a b] (case [#equalsData a c] error unit) unit)",
 "a Value of the two, looked up": f"(case [#lookupCoin [#unBData a] $ [#insertCoin [#unBData b] $ 1 [#insertCoin [#unBData c] $ 1 {E}]]] error unit)"})
job("two amounts at once: v holds >= n of token p and >= m ADA", "v p n m", [(val(ADA("1a00989680"), TOK(k1, "05")), by(k1), "5", "10000000")], [(val(ADA("1a00989680"), TOK(k1, "05")), by(k1), "6", "10000000"), (val(ADA("1a00989680"), TOK(k1, "05")), by(k1), "5", "10000001")], {
 "ours: lookupCoin twice": "[(\\ w (case [#lessThanInteger [#lookupCoin $ $ w] m] (case [#lessThanInteger [#lookupCoin p (bytes 61) w] n] unit))) [#unValueData v]]",
 "one valueContains (stdlib, Plinth, Scalus)": f"(case [#valueContains [#unValueData v] [#insertCoin p (bytes 61) n [#insertCoin $ $ m {E}]]] error unit)"})
job("ADA in v at least n", "v n", [(val(ADA("1a00989680")), "10000000"), (val(ADA("1a00989680"), TOK(k1, "05")), "3")], [(val(ADA("1a00989680")), "10000001")], {
 "ours: lookupCoin": "(case [#lessThanInteger [#lookupCoin $ $ [#unValueData v]] n] unit)",
 "valueContains, empty Value constant": f"(case [#valueContains [#unValueData v] [#insertCoin $ $ n {E}]] error unit)",
 "two strings from a pair constant": "(case [#lessThanInteger [(case (raw 7,7,6,1,1 ee) #lookupCoin) [#unValueData v]] n] unit)",
 "first of the map, twice (catalyst's fast one)": "(case [#lessThanInteger (case [#headList (case [#headList [#unMapData v]] (\\ _ #unMapData))] (\\ _ #unIData)) n] unit)"})
job("two values the same", "v w", [(val(ADA("1a00989680"), TOK(k1, "05")),) * 2], [(val(ADA("1a00989680"), TOK(k1, "05")), val(ADA("1a00989680"), TOK(k1, "06"))), (val(ADA("1a00989680")), val(ADA("1a00989680"), TOK(k1, "06")))], {
 "ours: equalsData": "(case [#equalsData v w] error unit)",
 "difference is empty (wsc-poc seize)": "(case [#unMapData [#valueData [#unionValue [#unValueData v] [#scaleValue -1 [#unValueData w]]]]] error unit)"})
job("l has exactly one element", "l", [(lst(k1),)], [(lst(k1, k2),), (lst(),)], {
 "ours: tail is empty": "(case [#tailList l] error unit)", "array length is 1": "(case [#lengthOfArray [#listToArray l]] error unit)"})
job("all of l different (catalyst pisUniqueSet, moved from numbers to keys)", "l", [(lst(k1, k2),)], [(lst(k1, k1),)], {
 "insertCoin into a Value, length": f"(case [#equalsInteger [#lengthOfArray [#listToArray l]] [#lengthOfArray [#listToArray [#unMapData [#valueData (case l [(\\ s [s s]) (\\ s x t [#insertCoin [#unBData x] $ 1 (case t [s s] {E})])] {E})]]]]] error unit)"})
job("at most one key of m (a map in hand) is left", "m", [("[#unMapData (data a0)]",), ("[#unMapData (data a10102)]",)], [("[#unMapData (data a201020304)]",)], {
 "opened": "(case m (\\ _ t (case t error unit)) unit)", "dropList 1": "(case [#dropList 1 m] error unit)"})
def go():
    for title, names, good, bad, ways in J:
        print(f"\n**{title}**\n\n| Net | Bits | Run | Way |\n|---|---|---|---|"); rows = []
        for w, t in ways.items():
            f = lambda body, a: build(f"(\\ ctx_ [(\\ {names} {body}) {' '.join(a)}])"); ok, runs = [], []
            for a in good: h, n = f(t, a); h0, n0 = f("unit", a); r, r0 = vm([dict(hex=h, args=["80"]), dict(hex=h0, args=["80"])]); ok.append(r["ok"]); runs.append(price(r) - price(r0)); z = ['0'] * len(a); b = f(t, z)[1] - f('unit', z)[1]
            bk = [not vm([dict(hex=f(t, a)[0], args=["80"])])[0]["ok"] for a in bad]
            rows.append((round(5.5 * b + sum(runs) / len(runs)), b, round(sum(runs) / len(runs)), w + ("" if all(ok) and all(bk) else f" WRONG good {ok} bad {bk}")))
        for r in sorted(rows, key=lambda r: ("WRONG" in r[3], r[0])): print("| " + " | ".join(map(str, r)) + " |")
if __name__ == "__main__": go()
