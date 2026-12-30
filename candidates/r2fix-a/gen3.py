"""gen3.py: the families that keep an input scan. B: any other script input is refused. C: Round 1's lock count plus a tagged payout. N: C without the count."""
import subprocess, sys; from pathlib import Path
from gen2 import OPEN, FIRST, VALUE, LOVE, FULL, SEARCH, H, C
SELF = {"G": "(case extra error (case [#equalsData lock [first w]] (case [#equalsData poster [first [first w]]] GO)))",
        "H": "(case extra error [open (\\ c _ (case [#equalsData lock c] (case [#equalsData poster [first c]] GO))) w])",
        "R": "(case extra error (case [#equalsData [#constrData tag [#mkCons poster extra]] [first w]] GO))",
        "E": "(case extra error (case [#equalsData poster [first [first w]]] GO))",
        "F": "(case extra error (case [#equalsData poster (case [#unConstrData [first w]] (\\ kt (case kt #headList)))] GO))"}
TAGT = "[#equalsData (case p (\\ _ #headList)) [#constrData 2 [#mkCons own extra]]]"
SCAN = {"count": """[walk [open (\\ r res (case res [open [open (\\ lock _ money _ t s
      (case [#equalsData r own] [(\\ z (case [#equalsData z lock] z)) [(case t s) s]] (case REST lock)))]]))] ins]""",
        "any": """[walk [open (\\ r res (case res [open [open (\\ cred _ money _ t s
      (case (case [#unConstrData cred] (\\ kind _ (case kind unit (case [#equalsData r own] error REST)))) [(case t s #equalsData) s]))]]))] ins]"""}
LE = "[#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]"
def prog(self="R", scan="count", full=False, tag=False, sep=True):
    pay = FULL if full else LOVE
    if tag: pay = f"(case {TAGT} false {pay})"
    go = f"[search [open (\\ a p (case [#equalsData a w] false {pay}))]]"
    rest = f"(case [#unConstrData red] (\\ tag fields (case (case tag txr {LE}) (case fields (\\ w extra {SELF[self].replace('GO', go)}) unit))))"
    return f"""(let ({OPEN} {FIRST} walk (\\ f raw [(case [#unListData raw] f) f]) {'' if full else VALUE}
      search (\\ test _ l (case l [walk (\\ h t s (case [test h] [(case t s) s] (\\ _ unit)))])))
[open [open (\\ ins txr cr (case cr (\\ red more (case more
 [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _
  (case [#dropList 6 txr] (\\ range [search [#equalsData poster]
    {SCAN[scan].replace('REST', rest)}])))]]))]))))]])"""
def nocount(self):
    s = {"R": "(case [#equalsData [#constrData tag [#mkCons poster extra]] [first w]] GO)", "E": "(case [#equalsData poster [first [first w]]] GO)",
         "F": "(case [#equalsData poster (case [#unConstrData [first w]] (\\ kt (case kt #headList)))] GO)"}[self]
    go = f"[search [open (\\ a p (case [#equalsData a w] false (case {TAGT} false {LOVE})))] extra]"
    return f"""(let ({OPEN} {FIRST} {VALUE} {SEARCH})
[open [open (\\ ins txr cr (case cr (\\ red more (case more
 [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _
  (case [#dropList 6 txr] (\\ range g (case g [search [#equalsData poster]
     [search [open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _
        (case [#unConstrData red] (\\ tag fields (case (case tag [#tailList txr] {LE})
            (case fields (\\ w extra {s.replace('GO', go)}) true)))))])))] unit ins unit]]))))]]))]))))]])"""
if __name__ == "__main__":
    out = {"r2fix-b/b1": prog("R", "any"), "r2fix-e/eb1": prog("E", "any"), "r2fix-f/fb1": prog("F", "any"),
           "r2fix-c/c1": prog("R", "count", tag=True), "r2fix-e/ec1": prog("E", "count", tag=True), "r2fix-f/fc1": prog("F", "count", tag=True),
           "r2fix-c/cn1": nocount("R"), "r2fix-e/ed1": prog("E", full=True), "r2fix-f/fd1": prog("F", full=True), "r2fix-e/e2": prog("E")}
    for k, s in out.items(): (C / f"{k}.src").write_text(s)
    names = [str(C / f"{k}.src") for k in out]
    subprocess.run([sys.executable, H / "bal.py", *[n for n in names if "/c" not in n and "ec" not in n and "fc" not in n]]); subprocess.run([sys.executable, H / "bal.py", *[n for n in names if "/c" in n or "ec" in n or "fc" in n]], env={**__import__("os").environ, "V": "c"})
