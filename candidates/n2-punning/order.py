"""Let-order sweep of the ramosn-based variants: only the padding before the first empty bytestring moves."""
import sys, itertools
from ramo import *
import uplc, cost
def orders(defs, deps, body):
    for p in itertools.permutations(defs):
        if any(d in p and p.index(d) > p.index(n) for n in p for d in deps.get(n, ())): continue
        yield p, "".join(f"(let ({n} {defs[n]}) " for n in p) + body + ")" * len(p)
def pr(s):
    r = cost.score(uplc.parse(s)); return r["award"], r["bits"], r["bytes"], round(r["steps"]), r
def split(s):  # lets of open, cred, find, lov/ada are independent of the body
    return s
if __name__ == "__main__":
    out = []
    for lname, ldef, kw in (("lov", LV.split(" ", 1)[1], lv), ("ada", "[#lookupCoin $ $]", {})):
        full = make("tmp", lov2="", lov1="", **kw)
        body = full[full.index("[open [open (\\ ins"):]; body = body[:-2]
        find = {**P, **kw}["find"].replace("EE", {**P, **kw}["E"]).replace("RET", P["ret"])
        for p, s in orders({"open": P["open"], "cred": P["cred"], "find": find, lname: ldef}, {"cred": ["open"], "find": ["cred"]}, body):
            out.append((*pr(s)[:4], lname, p, s))
    out.sort(key=lambda x: x[:2])
    for o in out: print(*o[:6])
    (D / "r3-order.src").write_text(out[0][6] + "\n")
