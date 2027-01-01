"""probes.py: side effects of the protocol 11 builtins on the judge's own machine. Each line: what, bits of the term, its run, or why it fails."""
from run import *
M1 = "a1d8799f41aaff05"; M2 = "a2d8799f41aaff05d8799f41bbff06"        # redeemers: one entry, two
T1 = f"(case [#unMapData (data {M1})] (\\ _ t t))"; T2 = f"(case [#unMapData (data {M2})] (\\ _ t t))"
V = "[#unValueData (data a240a1401a02faf08041cca14574" + "6f6b656e05)]"   # 50 ADA and 5 tokens
is_ = lambda x, n: f"(case [#subtractInteger {x} {n}] unit)"
P = {
 "tail of one redeemer -> mapData -> unValueData, looked up: 0": f"(case [#lookupCoin $ $ [#unValueData [#mapData {T1}]]] unit)",
 "the same with two redeemers": f"(case [#lookupCoin $ $ [#unValueData [#mapData {T2}]]] unit)",
 "unValueData: a zero amount": "(case [#lookupCoin $ $ [#unValueData (data a140a14000)]] unit)",
 "unValueData: keys in the wrong order": "(case [#lookupCoin $ $ [#unValueData (data a241bba1400141aaa14001)]] unit)",
 "unValueData: a key twice": "(case [#lookupCoin $ $ [#unValueData (data a241aaa1400141aaa14001)]] unit)",
 "unValueData: an empty inner map": "(case [#lookupCoin $ $ [#unValueData (data a141aaa0)]] unit)",
 "unValueData: a list": "(case [#lookupCoin $ $ [#unValueData (data 80)]] unit)",
 "unValueData: a negative amount": is_("[#lookupCoin $ $ [#unValueData (data a140a14020)]]", -1),
 "lookupCoin: a key of 40 bytes gives 0": f"(case [#lookupCoin (bytes {'aa'*40}) $ {V}] unit)",
 "insertCoin: replaces, doesn't add": is_(f"[#lookupCoin $ $ [#insertCoin $ $ 7 {V}]]", 7),
 "insertCoin: amount 0 deletes": f"(case [#lookupCoin $ $ [#insertCoin $ $ 0 {V}]] unit)",
 "insertCoin: a key of 33 bytes": f"(case [#lookupCoin $ $ [#insertCoin (bytes {'aa'*33}) $ 1 (raw 13 0)]] unit)",
 "unionValue adds": is_(f"[#lookupCoin (bytes cc) (bytes 746f6b656e) [#unionValue {V} {V}]]", 10),
 "scaleValue by 0 is empty": f"(case [#lookupCoin $ $ [#scaleValue 0 {V}]] unit)",
 "scaleValue by -1": is_(f"[#lookupCoin (bytes cc) (bytes 746f6b656e) [#scaleValue -1 {V}]]", -5),
 "valueContains: a negative on the right": f"(case [#valueContains {V} [#insertCoin $ $ -1 (raw 13 0)]] unit unit)",
 "valueContains: an empty right side is true": f"(case [#valueContains {V} (raw 13 0)] error unit)",
 "valueData then unMapData: a list of 2": f"(case (case [#unMapData [#valueData {V}]] (\\ _ #tailList)) error unit)",
 "serialiseData: first byte of a map of one is 161": is_(f"[#indexByteString [#serialiseData (data {M1})] 0]", 161),
 "serialiseData: first byte of a map of two is 162": is_(f"[#indexByteString [#serialiseData (data {M2})] 0]", 162),
 "sliceByteString clamps": is_("[#lengthOfByteString [#sliceByteString -3 99 (bytes aabbcc)]]", 3),
 "consByteString refuses 256": "(case [#lengthOfByteString [#consByteString 256 $]] unit unit)",
 "readBit past the end": "(case [#readBit (bytes aa) 8] unit unit)",
 "integerToByteString: width too small": "(case [#lengthOfByteString [#integerToByteString true 1 256]] unit unit)",
 "integerToByteString: 0 with width 0 is empty": "(case [#lengthOfByteString [#integerToByteString true 0 0]] unit)",
 "dropList past the end gives []": f"(case [#dropList 9 {T1}] error unit)",
 "dropList negative keeps all": f"(case [#dropList -1 [#unMapData (data {M1})]] (\\ _ _ unit))",
 "mkCons onto the redeemers' tail, then a Value": is_("[#lookupCoin $ $ [#unValueData [#mapData [#mkCons [#headList [#unMapData (data a140a14005)]] " + T1 + "]]]]", 5),
 "the same with two redeemers ": is_("[#lookupCoin $ $ [#unValueData [#mapData [#mkCons [#headList [#unMapData (data a140a14005)]] " + T2 + "]]]]", 5),
 "chooseData waits for all six": "(case [#chooseData (data 80) error error unit error error] unit)",
 "chooseData picks the list branch": "(case [#chooseData (data 80) 1 1 0 1 1] unit)",
 "equalsData on a list": f"(case [#equalsData (data 80) [#unListData (data 80)]] unit unit)",
}
if __name__ == "__main__":
    for k, s in P.items():
        try: h, n = build(f"(\\ c {s})"); r = many(h, ["d87980"])[0]
        except Exception as e: print(f"{k:62} ERR {e!r}"[:200]); continue
        print(f"{k:62} {n - 28:4} bits  {'ok %.2f' % price(r) if r['ok'] else 'FAILS ' + r['why'][:80]}")
