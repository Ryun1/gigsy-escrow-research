"""gen4.py: one-redeemer family, second form. The success value is itself the function that eats the tail; the redeemer count is one tailList."""
import subprocess, sys; from pathlib import Path
from gen2 import OPEN, FIRST, VALUE, LOVE, FULL, H, C, SELF
SEARCH = "search (\\ test y raw [(\\ p [(case [#unListData raw] p) p]) (\\ h t s (case [test h] [(case t s) s] y))])"
TAGT = "[#equalsData (case p (\\ _ #headList)) [#constrData 2 [#mkCons own extra]]]"
LE = "[#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]]"
def prog(self="A", full=False, count=True, tag=False):
    pay = FULL if full else LOVE
    if tag: pay = f"(case {TAGT} false {pay})"
    go = f"[search [open (\\ a p (case [#equalsData a w] false {pay}))] (\\ _ extra)]"
    core = f"""(case g [search [#equalsData poster]
     [search [open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _
        (case [#unConstrData red] (\\ tag fields
          (case (case tag [#tailList txr] {LE})
            (case fields (\\ w extra {SELF[self].replace('GO', go)}) true)))))])))] (\\ _ unit) ins]])"""
    if count: core = f"(case [#tailList [#unMapData (case g (\\ _ #headList))]] error {core})"
    return f"""(let ({OPEN} {FIRST} {'' if full else VALUE} {SEARCH})
[open [open (\\ ins txr cr (case cr (\\ red more (case more
 [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _
  (case [#dropList 6 txr] (\\ range g {core})))]]))]))))]])"""
if __name__ == "__main__":
    out = {"r2fix-a/a4": prog(), "r2fix-e/ea4": prog("E"), "r2fix-f/fa4": prog("F"), "r2fix-d/d4": prog(full=True), "r2fix-d/ed4": prog("E", True), "r2fix-d/fd4": prog("F", True)}
    tg = {"r2fix-c/cn4": prog("A", count=False, tag=True), "r2fix-e/ecn4": prog("E", count=False, tag=True), "r2fix-f/fcn4": prog("F", count=False, tag=True)}
    for k, s in (out | tg).items(): (C / f"{k}.src").write_text(s)
    subprocess.run([sys.executable, H / "bal.py", *[C / f"{k}.src" for k in out]]); subprocess.run([sys.executable, H / "bal.py", *[C / f"{k}.src" for k in tg]], env={**__import__("os").environ, "V": "c"})
