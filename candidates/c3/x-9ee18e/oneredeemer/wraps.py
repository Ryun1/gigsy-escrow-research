"""d-single with the map named over the whole last expression (0 bits), and the proof wrapped round an opening or put beside the own-input test."""
import gen as G
from gen import *
T = "[#tailList [#unMapData m]]"; PM = "(case [#unMapData m] (\\ _ #chooseList))"
V = f"(case tag cre {D})"; R0 = f"[#lessThanEqualsInteger {START}]"; A = f"(\\ w ex [#equalsData {K}])"
def end(a, v=V): return f"(case [(\\ m [(case fs {a} {R0}) {v}]) {SIG}] unit)"
EQ = "(case [#equalsData r own] false (constr 1 res))"; assert EQ in A
G.out.clear(); G.out.update({
 "UNSAFE-w-free-name": end(A),
 "w-own-tail": end(A.replace(EQ, f"(case [#equalsData r own] false (case {T} error (constr 1 res)))")),
 "w-own-pick": end(A.replace(EQ, f"(case [#equalsData [{PM} r res] own] false (constr 1 res))")),
 "w-winner-tail": end(f"(case {T} error {A})"),
 "w-winner-pick": end(f"[{PM} {A} unit]"),
 "w-address-pick": end(f"(\\ w ex [#equalsData {KEY('[O ' + PM + ' w]')}])"),
 "w-range-tag": f"(case (case tag [#tailList [#unMapData (case g {N})]] nil) error (case [(case fs {A} {R0}) [(\\ _ {V}) {SIG}]] unit))",
})
if __name__ == "__main__":
    for k in G.out: show(k)
