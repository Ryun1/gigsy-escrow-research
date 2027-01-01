"""probe.py: does the judge's machine take these constants and terms? prints ok/why, bits and run"""
from run import *
P = {
 "empty Value": "(\\ c (case [#lookupCoin $ $ (raw 13 0)] unit))",
 "Value one entry": "(\\ c (case [#lookupCoin $ $ (raw 13 1e1e0000001000)] error unit))",
 "case on Value": "(\\ c (case (raw 13 0) unit))",
 "list of unit, head": "(\\ c (case (raw 7,5,3 10) (\\ x _ x)))",
 "headList unit list": "(\\ c [#headList (raw 7,5,3 10)])",
 "pair of strings to lookupCoin": "(\\ c (case [(case (raw 7,7,6,1,1 ee) #lookupCoin) (raw 13 0)] unit))",
 "two strings to lookupCoin": "(\\ c (case [#lookupCoin $ $ (raw 13 0)] unit))",
 "array of unit const": "(\\ c [#indexArray (raw 7,12,3 10) 0])",
 "list of bool const": "(\\ c (case (raw 7,5,4 100) (\\ b r (case b unit))))",
 "pair unit unit": "(\\ c (case (raw 7,7,6,3,3 -) (\\ a b a)))".replace("-", ""),
 "list int const drop": "(\\ c (case (raw 7,5,0 1000000100) (\\ n r (case n error unit))))",
}
for k, s in P.items():
    try: h, n = build(s); r = many(h, ["d87980"])[0]
    except Exception as e: print(k, "ERR", repr(e)[:150]); continue
    print(f"{k:32} {n-24-4:4} bits  {'ok %.2f' % price(r) if r['ok'] else 'FAILS ' + r['why']}")
