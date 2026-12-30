"""gen2.py: the one-redeemer family (A, EA, FA, and D = A with the whole value), one search for all three lists."""
import subprocess, sys; from pathlib import Path
H = Path(__file__).resolve().parent; C = H.parent
OPEN = "open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
FIRST = "first [open (\\ a _ a)]"
SEARCH = "search (\\ test y raw [(\\ p [(case [#unListData raw] p) p]) (\\ h t s (case [test h] [(case t s) s] (\\ _ y)))])"
VALUE = "value (\\ v _ [#lookupCoin $ $ [#unValueData v]])"
LOVE = "[#lessThanEqualsInteger (case money value) (case p value)]"
FULL = "[#valueContains [#unValueData [#headList p]] [#unValueData [#headList money]]]"
SELF = {"A": "(case [#equalsData [#constrData tag [#mkCons poster extra]] [first w]] GO)",
        "E": "(case [#equalsData poster [first [first w]]] GO)",
        "F": "(case [#equalsData poster (case [#unConstrData [first w]] (\\ kt (case kt #headList)))] GO)"}
REDS = "[#unMapData [#headList [#tailList g]]]"
def prog(self="A", full=False, count=True, extra=""):
    pay = FULL if full else LOVE
    go = f"[search [open (\\ a p (case [#equalsData a w] false {pay}))] extra]"
    core = f"""(case g [search [#equalsData poster]
     [search [open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _
        (case [#unConstrData red] (\\ tag fields
          (case (case tag [#tailList txr] [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]])
            (case fields (\\ w extra {SELF[self].replace('GO', go)}) true)))))])))] unit ins unit]])"""
    if count: core = f"(case {REDS} (\\ _ m (case m error {core})))"
    return f"""(let ({OPEN} {FIRST} {'' if full else VALUE}
      {SEARCH})
[open [open (\\ ins txr cr (case cr (\\ red more (case more
 [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _
  (case [#dropList 6 txr] (\\ range g {core})))]]))]))))]])"""
if __name__ == "__main__":
    out = {"r2fix-a/a3": prog(), "r2fix-e/ea1": prog("E"), "r2fix-f/fa1": prog("F"), "r2fix-d/d1": prog(full=True), "r2fix-d/ed1": prog("E", True), "r2fix-d/fd1": prog("F", True)}
    for k, s in out.items(): (C / f"{k}.src").write_text(s)
    subprocess.run([sys.executable, H / "bal.py", *[C / f"{k}.src" for k in out]])
