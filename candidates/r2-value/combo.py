"""Every combination of the near-neutral value rewrites, with every legal order of the shared definitions."""
from v import *
import itertools
sys.path.insert(0, str(R/"lab")); import cost, uplc
D = dict(f0="(\\ x (case [#unConstrData x] (\\ _ #headList)))", f1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])")
head = B[:B.index("(let (")]; rest = B[B.index("ada [#lookupCoin $ $])")+len(ADA)+1:]
FIND = B[B.index("find (\\ k v")+5:B.index(" ada [#lookupCoin")]
LO, LP = "[ada [#unValueData [f1 "+OWN+"]]]", "[ada [#unValueData [f1 o]]]"
res = {}
for lov, ff, rh, mark, own in itertools.product(("ada", "lov", "inline-lock"), (0, 1, 2, 3), (0, 1), ("datum", "f0 datum"), (0, 1)):
    d = dict(D); body = rest; fi = FIND
    if lov == "ada": d["ada"] = "[#lookupCoin $ $]"; dep = []
    elif lov == "lov": d["lov"] = "(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"; body = r(body, (LO, "[lov "+OWN+"]"), (LP, "[lov o]")); dep = [("f1", "lov")]
    else: continue
    if own:
        o2 = OWN; f = "funded [#lessThanEqualsInteger "+(LO if lov == "ada" else "[lov "+OWN+"]")+"]"; get = (LO if lov == "ada" else "[lov "+OWN+"]").replace(OWN, "own")
        body = r(body, (f, "own "+OWN), ("[funded ", "[#lessThanEqualsInteger "+get+" "), ("[f0 o]))] purpose))", "[f0 o]))] own))"))
    if rh:
        fi = r(fi, (RET, "h"), (CHK, "[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 [f1 z]]]]"))
        body = body.replace(OWN, "[f1 "+OWN+"]"); body = r(body, (T, "[f0 [f0 [f0 (case (case tag"), (("own" if own else "purpose")+"))]]", "range))]]]"))
    if mark != "datum":
        body = body.replace(" datum [f0 o])", " datum o)").replace("(\\ o (case ", "(\\ o [f0 (case "); body = r(body, (" datum o)", " datum o)]"))
    if ff:
        d["ff"] = "(\\ x [f0 [f0 x]])"; dep = dep + [("f0", "ff")]
        if ff & 1: fi = fi.replace("[f0 [f0 [f1 h]]]", "[ff [f1 h]]").replace("[f0 [f0 z]]", "[ff z]").replace("[f0 [f0 [f1 z]]]", "[ff [f1 z]]"); dep = dep + [("ff", "find")]
        body = body.replace("[f0 [f0 [f0 range]]]", "[ff [f0 range]]")
        if ff & 2: body = r(body, (T, "[ff (case (case tag"), (("range" if rh else "own" if own else "purpose")+"))]]", ("range" if rh else "own" if own else "purpose")+"))]"))
    d["find"] = fi; dep = dep + [("f0", "find"), ("f1", "find")]; best = None
    for o in itertools.permutations(d):
        if any(o.index(a) > o.index(b) for a, b in dep): continue
        s = head+"(let ("+" ".join(k+" "+d[k] for k in o)+")"+body; t = uplc.parse(s); n = uplc.bits(t)
        if best is None or n < best[0]: best = (n, s, t)
    try: c = cost.score(best[2])
    except (uplc.Fail, AssertionError) as e: res[(lov, ff, rh, mark, own)] = (99999, "FAILS", ""); continue
    res[(lov, ff, rh, mark, own)] = (c["award"], f"{c['bytes']} bytes {c['bits']} bits {c['steps']:.1f} steps", best[1])
for k, v in sorted(res.items(), key=lambda kv: kv[1][0]): print(v[0], v[1], "lovelace=%s ff=%d return-h=%d marker=%s own-let=%d" % k)
(H/"small-215.src").write_text(res[("lov", 3, 0, "datum", 0)][2])
(H/"ff-216.src").write_text(res[("ada", 3, 0, "datum", 0)][2])
