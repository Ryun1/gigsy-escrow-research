"""Shop with the opener that hands its continuation back (swap's 844-bit layout, tools-b87ff1/out/check.86431.src): one continuation opens option and datum, telling them apart by whether fields are left."""
from price import *
C = scored("shop"); OPS = {"self": "(\\ k x [(case (case [#unConstrData x] #dropList) k) k])"}
M = "[#unMapData [#headList [#dropList 8 t]]]"; P = f"(case {M} (\\ _ #chooseList))"; L = "[#unListData (case t (\\ _ #headList))]"
def prog(want, bind, val, pre="", mid="%s", lt=False):
    look = f"[#lookupCoin $ $ [#unValueData {val}]]"
    test = f"(case [#equalsData a m] {'true' if lt else 'false'} " + (f"[#lessThanInteger {look} {want}])" if lt else f"[#lessThanEqualsInteger {want} {look}])"); hit, miss = "unit", "(case r [o s])"
    loop = f"(case {L} [o (\\ a v s r (case {test} {hit + ' ' + miss if lt else miss + ' ' + hit}))])"
    return f"[(\\ o [o [o (\\ _ t _ i _ (case [#tailList i] [o (\\ m f z {bind % loop} )]))]]) {OPS['self']}]"
V = {"price-named": prog("[#unIData p]", "(case f (\\ p _ _ %s) [o z m])", f"(case v {P})"),
     "price-named-lt": prog("[#unIData p]", "(case f (\\ p _ _ %s) [o z m])", f"(case v {P})", lt=True),
     "price-head": prog("[#unIData [#headList f]]", "(case f (\\ _ _ _ %s) [o z m])", f"(case v {P})"),
     "check-at-price": prog(f"[#unIData (case f {P})]", "(case f (\\ _ _ _ %s) [o z m])", "[#headList v]")}
for n, s in V.items():
    r = price(s, C); print(n, r and (r[0], round(r[1], 3), round(r[2], 3), "real", r[3])); (H / f"shop-self-{n}.src").write_text(s + "\n")
