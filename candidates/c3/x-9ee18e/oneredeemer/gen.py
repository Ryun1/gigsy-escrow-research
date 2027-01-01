"""Writes and prices the END variants of the one-redeemer lane."""
import sys; sys.path.insert(0, "/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions")
import price as P
from pathlib import Path
H = Path(__file__).resolve().parent; ctx = P.scored("escrow")
N = "(\\ _ #headList)"
SIG = "(case g [W [#equalsData cre]])"
START = f"[#unIData (case [#unConstrData bnd] {N})]"
D = "[#unIData [#headList dl]]"
I = "(\\ d _ [#unIData d])"
def KEY(cred=None, i1="kt", i2="kt"):
    cred = cred or f"(case [#unConstrData w] {N})"
    return f"(case [#unConstrData {cred}] (\\ kt [W [#equalsData [#constrData {i1} [#mkCons w [#mkCons [O {N} [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]] [#mkCons [#constrData {i2} ex] closed]]]]] (case tx {N})]))"
def prog(final): return f"(let (W (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])) O (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) ) [O [O (\\ ins tx cr (case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl nil _ (case [#dropList 6 tx] [O [O (\\ bnd closed _ g\n {final})]]))]]))]))))))]])"
K = KEY(); QB = f"[(case tag #unMapData (\\ _ [#unConstrData bnd])) {SIG}]"
out = {
 "UNSAFE-ctl-single": f"(case [(case fs (\\ w ex [#equalsData {K}]) [#lessThanEqualsInteger {START}]) [(\\ _ (case tag cre {D})) {SIG}]] unit)",
 "ctl-live": f"(case [(case fs (\\ w ex (case [#equalsData cre {K}] #tailList)) [#lessThanInteger {D}]) [(case tag #unMapData (\\ _ {START})) {SIG}]] error unit)",
 "UNSAFE-sb": f"(case [(case {QB} (\\ _ l (case l (\\ s _ [#lessThanEqualsInteger [#unIData s]]) [#equalsData cre]))) (case fs (\\ w ex {K}) {D})] unit)",
 "ift-constr": f"(case (case [(case tag #unMapData (\\ _ (constr 0 {START}))) {SIG}] (case fs (\\ w ex [#ifThenElse [#equalsData cre {K}]]) [#lessThanInteger {D}])) error unit)",
 "ift-unit": f"(case (case [(case tag #unMapData (\\ _ unit)) {SIG}] (case fs (\\ w ex [#ifThenElse [#equalsData cre {K}]]) [#lessThanInteger {D} {START}])) error unit)",
 "UNSAFE-ift-dl": f"(case (case [(case tag #unMapData (\\ _ dl)) {SIG}] (case fs (\\ w ex [#ifThenElse [#equalsData cre {K}]]) (\\ d _ [#lessThanInteger [#unIData d] {START}]))) error unit)",
}
def show(k):
    s = prog(out[k]); (H / f"{k}.src").write_text(s + "\n"); p = P.price(s, ctx)
    print(f"{k:14}", p and (p[0], round(p[1], 1), round(p[2], 2)), [round(P.price(s, [c])[1], 1) for c in ctx] if p else "")
if __name__ == "__main__":
    for k in (sys.argv[1:] or out): show(k)
