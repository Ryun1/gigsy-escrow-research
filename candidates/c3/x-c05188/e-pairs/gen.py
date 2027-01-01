"""Layouts where both paths end in a comparison and false is right (fc's frame), with other ways to hand out the poster's key."""
import sys; sys.path.insert(0, "/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions")
import price as P
from pathlib import Path
H = Path(__file__).resolve().parent; ctx = P.scored("escrow")
N = "(\\ _ #headList)"
C = "[#equalsData cre]"
def pay(N=N, cred=None):
    cred = cred or f"(case [#unConstrData w] {N})"
    return f"(case [#unConstrData {cred}] (\\ kt [W [#equalsData [#constrData kt [#mkCons w [#mkCons [O {N} [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]] [#mkCons [#constrData kt ex] closed]]]]] (case tx {N})]))"
MAP = f"(case g [W {C}])"
def prog(final, lets=""):
    return f"(let (W (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])) O (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) {lets}) [O [O (\\ ins tx cr (case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl nil _ (case [#dropList 6 tx] [O [O (\\ bnd closed _ g {final})]]))]]))]))))))]])"
def frame(sel, start=f"[#unIData (case [#unConstrData bnd] {N})]", KEY=None):
    return f"(case [(case fs (\\ w ex [#equalsData {KEY or pay()}]) [#lessThanEqualsInteger {start}]) {sel}] unit)"
I = "(\\ d _ [#unIData d])"
L = f"[(case tag #tailList (\\ _ dl)) [#unMapData {MAP}]]"
out = {
 "d6a": prog(frame(f"(case (case [#unMapData {MAP}] (\\ _ t (case tag t dl))) {I} cre)")),
 "d6b": prog(frame(f"(case {L} {I} cre)")),
 "d6i": prog(frame(f"(case {L} I cre)", "[O I bnd]"), f"I {I}"),
}
if __name__ == "__main__":
    for k, s in out.items():
        (H / f"{k}.src").write_text(s + "\n"); print(k, P.price(s, ctx))
