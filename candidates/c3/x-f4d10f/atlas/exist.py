from tool import *
js = [dict(hex=hexof(f"(\\ c [(\\ x unit) #{ALL[n]}])"), args=["00"]) for n in range(128)]
r = vm(js)
print("decode and evaluate:", [ALL[n] for n in range(128) if r[n]["ok"]])
print("refused:", {ALL[n]: r[n]["why"][:90] for n in range(128) if not r[n]["ok"]})
T = {"int as result": "(\\ c 1)", "true": "(\\ c true)", "unit": "(\\ c unit)", "constr0": "(\\ c (constr 0))",
 "listToArray": "(\\ c [(\\ x unit) [#listToArray [#unListData c]]])", "indexArray": "(\\ c [(\\ x unit) [#indexArray [#listToArray [#unListData c]] 1]])", "lengthOfArray": "(\\ c [(\\ x unit) [#lengthOfArray [#listToArray [#unListData c]]]])",
 "multiIndexArray": "(\\ c [(\\ x unit) [#multiIndexArray nil [#listToArray [#unListData c]]]])",
 "expMod": "(\\ c [(\\ x unit) [#expModInteger 2 3 5]])", "readBit": "(\\ c [(\\ x unit) [#readBit (bytes 01) 0]])", "countSetBits": "(\\ c [(\\ x unit) [#countSetBits (bytes 01)]])",
 "b2i": "(\\ c [(\\ x unit) [#byteStringToInteger true (bytes 01)]])", "and": "(\\ c [(\\ x unit) [#andByteString true (bytes 01) (bytes 03)]])", "xor": "(\\ c [(\\ x unit) [#xorByteString true (bytes 01) (bytes 03)]])",
 "insertCoin": "(\\ c [(\\ x unit) [#insertCoin $ $ 5 [#unValueData (data a0)]]])", "scale": "(\\ c [(\\ x unit) [#scaleValue 2 [#unValueData (data a0)]]])", "case pair": "(\\ c (case [#unConstrData (data d87980)] (\\ a b unit)))",
 "case value": "(\\ c (case [#unValueData (data a0)] (\\ a b unit)))", "case data": "(\\ c (case c (\\ a b unit)))", "case bytes":"(\\ c (case $ unit))",
 "case array": "(\\ c (case [#listToArray [#unListData c]] (\\ a b unit) unit))", "case int more branches": "(\\ c (case 0 unit unit unit))", "case list 1 branch": "(\\ c (case [#unListData c] (\\ a b unit)))"}
for k, x in zip(T, vm([dict(hex=hexof(s), args=["9f010203ff"]) for s in T.values()])): print(k, x)
