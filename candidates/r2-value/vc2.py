"""More exact token-neutral forms. Costs only."""
from vc import *
W = {}
own = "[f1 "+OWN+"]"
# output's ADA entry on top of the lock's own token tail, compared with the whole lock
W["vc-swap-head"] = r(B, (" "+ADA, ""), (FUN, "lv "+own+" locked [#unValueData lv] tail [#tailList [#unMapData lv]]"), (PK, "[#valueContains [#unValueData [#mapData [#mkCons [#headList [#unMapData [f1 o]]] tail]]] locked]"))
# add the lock's token tail to the output, compared with the whole lock
W["vc-add-tail"] = r(B, (" "+ADA, ""), (FUN, "lv "+own+" locked [#unValueData lv] tail [#unValueData [#mapData [#tailList [#unMapData lv]]]]"), (PK, "[#valueContains [#unionValue [#unValueData [f1 o]] tail] locked]"))
# strip with a branch instead of headList
W["vc-strip-case"] = r(B, (" "+ADA, ""), (FUN, "locked (case [#unMapData "+own+"] (\\ h _ [#unValueData [#mapData [#mkCons h [#mkNilPairData unit]]]]))"), (PK, "[#valueContains [#unValueData [f1 o]] locked]"))
W["insert"] = r(B, (ADA, "e $"), (FUN, "locked [#insertCoin e e [#lookupCoin e e [#unValueData "+own+"]] [#unValueData [#mapData [#mkNilPairData unit]]]]"), (PK, "[#valueContains [#unValueData [f1 o]] locked]"))
for n, s in W.items():
    (H/(n+".src")).write_text(s); t = uplc.parse(s); print(n, uplc.bits(t), "bits", uplc.size(t), "bytes", end="  ")
    try: print("award", cost.score(t)["award"])
    except NotImplementedError as e: print("no local cost for", e)
