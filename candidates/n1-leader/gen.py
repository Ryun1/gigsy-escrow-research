"""Leader designs: flagless find; the one-lock rule is 'the first input with my credential is me'. Exact self-award variants."""
import sys, itertools
sys.path[:0] = ['candidates/n1-tools', 'candidates/auto', 'lab']
import uplc, cost
from pathlib import Path
F0 = "f0 (\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1 = "f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
ADA = "ada [#lookupCoin $ $]"; CRED = "cred (\\ i [f0 [f0 [f1 i]]])"
FIND = "find (\\ k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] (case t [s s]) h))])"
# hit returns the output (all users want f1 of an input ... or f0 of an output): g is applied to the hit
FINDG = "find (\\ g k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] (case t [s s]) [g h]))])"
# hit hands back k's sibling: key is the leader's output address etc.
OPEN = "(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ zero ins (case [#dropList 7 ins] (\\ range signers "
TIME = "[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
OUTS = "(case ins (\\ _ #tailList))"
def close(s):
    st = []; o = []
    for c in s:
        if c in "([": st.append(c)
        if c in ")]":
            while st[-1] != {')': '(', ']': '['}[c]: o.append({'(': ')', '[': ']'}[st.pop()])
            st.pop()
        o.append(c)
    return "".join(o) + "".join({'(': ')', '[': ']'}[c] for c in reversed(st))
def prog(lets, body): return close("(\\ ctx (let (" + " ".join(lets) + ") " + OPEN + body)
V = {}
SIG = "(case signers [find (\\ x x) [f0 datum]])"
EXA = lambda sel: f"(case [#unConstrData [f0 {sel}]] (\\ q (case q #headList #listData)))"
PAY = "(\\ win rest (case rest error [find (\\ o (case [funded [ada [#unValueData [f1 o]]]] red [f0 o])) win]))"
LOCK = {
 # quad: the record of r2-internals, k(h) = reference of the first input sharing h's credential
 "quad": "[f1 (case ins [find (\\ h [f0 (case ins [find cred [cred h]])]) [f0 purpose]])]",
 # leader by address first: same reference key but the inner scan is started from the hit only
 "hit":  "[f1 (case ins [find (\\ h (case [#equalsData [f0 h] [f0 purpose]] red [f0 (case ins [find cred [cred h]])])) [f0 purpose]])]",
}
for n, l in LOCK.items():
    V[n] = prog([F0, F1, CRED, FIND, ADA], f"(let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData [f1 {l}]]]]) (case [#equalsData {EXA('[f0 (case (case tag '+OUTS+' '+TIME+') (case fields '+PAY+' range))]')} {SIG}] unit)")
if __name__ == "__main__":
    import check
    for n, s in V.items():
        p = Path("candidates/n1-leader") / f"{n}.src"; p.write_text(s + "\n")
    check.main([f"candidates/n1-leader/{n}.src" for n in V])
