"""facts.py: what `case` and some builtins do on the judge's machine (the program ignores its argument)"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(R/"candidates/c3/x-f4d10f/atlas")); import tool
T={"case unit, 1 branch":"(case unit unit)","case unit, 2 branches":"(case unit unit error)","case true, 3 branches":"(case true error unit error)","case false, 1":"(case false unit)",
"case nil, 3 branches":"(case nil error unit error)","case nil, 2":"(case nil error unit)","case -1":"(case -1 unit unit)","case pair, 2":"(case [#unConstrData (data d87980)] (\\ a b unit) error)",
"case pair, 1":"(case [#unConstrData (data d87980)] (\\ a b unit))","case constr 1 on 2":"(case (constr 1) error unit)",
"case error term":"(case error unit)","equalsData with a list":"(case [#equalsData (data 01) nil] unit unit)",
"dropList 1e6 of nil":"(case [#dropList 1000000 nil] error unit)","dropList 5e6 of nil":"(case [#dropList 5000000 nil] error unit)","dropList 6e6 of nil":"(case [#dropList 6000000 nil] error unit)","dropList -5e12 of nil":"(case [#dropList -5000000000000 nil] error unit)",
"insertCoin 0":"(case [#equalsInteger 0 [#lookupCoin $ $ [#insertCoin $ $ 0 [#unValueData (data a0)]]]] error unit)",
"insertCoin -5":"(case [#equalsInteger -5 [#lookupCoin $ $ [#insertCoin $ $ -5 [#unValueData (data a0)]]]] error unit)",
"valueContains, -5 asked":"(case [#valueContains [#unValueData (data a0)] [#insertCoin $ $ -5 [#unValueData (data a0)]]] unit unit)",
"valueContains, 0 asked":"(case [#valueContains [#unValueData (data a0)] [#insertCoin $ $ 0 [#unValueData (data a0)]]] error unit)",
"lookupCoin, 33-byte name":"(case [#equalsInteger 0 [#lookupCoin (bytes "+"11"*33+") $ [#unValueData (data a0)]]] error unit)",
"insertCoin, 33-byte name":"(case [#equalsInteger 0 [#lookupCoin $ $ [#insertCoin (bytes "+"11"*33+") $ 1 [#unValueData (data a0)]]]] error unit)",
"slice from a negative start":"(case [#equalsByteString (bytes 00) [#sliceByteString -99999999999 1 (bytes 00)]] error unit)","slice from beyond the end":"(case [#equalsByteString $ [#sliceByteString 99999999999 1 (bytes 00)]] error unit)"}
for (k,s),r in zip(T.items(),tool.vm([dict(hex=tool.hexof(f"(\\ _ {s})"),args=["d87980"]) for s in T.values()])): print(f"{k:32} {'yes' if r['ok'] else 'NO: '+str(r.get('why'))[:120]}  mem {r.get('mem')} cpu {r.get('cpu')}")
