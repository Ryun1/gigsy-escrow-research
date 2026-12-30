"""what the fast evaluator can run"""
KNOWN = set("headList tailList dropList mkCons unConstrData unListData unMapData unIData equalsData lessThanEqualsInteger lessThanInteger constrData listData iData equalsInteger nullList unBData equalsByteString addInteger subtractInteger mkNilData chooseList ifThenElse".split())
def names(t): return [(t[i - 1] if i else "", x, t[i + 1] if i + 1 < len(t) else "", t[i + 2] if i + 2 < len(t) else "") for i, x in enumerate(t)]
def multi(t): return any(x == "s" and p != "b" and int(c) > 1 for p, x, a, c in names(t))
def unknown(t):
    return sorted({a for p, x, a, c in names(t) if x == "b"} - KNOWN) + sorted({"constant " + a for p, x, a, c in names(t) if x == "kd" and a != "82d87980d87a80"}) + ["bytes constant"] * ("ky" in t)
def check(t):
    u = unknown(t)
    if u: raise ValueError(", ".join(u))
