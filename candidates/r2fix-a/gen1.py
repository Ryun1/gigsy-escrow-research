"""gen1.py: write E and F programs from shared parts, so each edit is one word."""
import subprocess, sys; from pathlib import Path
H = Path(__file__).resolve().parent; C = H.parent
OPEN = "(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
VAL = "(\\ v _ [#lookupCoin $ $ [#unValueData v]])"
TESTO = "[open (\\ a p (case [#equalsData a w] false [#lessThanEqualsInteger (case money value) (case p value)]))]"
FIRST = "[open (\\ a _ a)]"
START3 = "[open [open [open (\\ a _ _ _ a)]] range]"; STARTF = "[first [first [first range]]]"
E_ = "[open [open (\\ h _ _ (case [#equalsData poster h] SEARCH))] w]"
E_F = "(case [#equalsData poster [first [first w]]] SEARCH)"
F_ = "[open (\\ c _ (case [#equalsData poster (case [#unConstrData c] (\\ kt (case kt #headList)))] SEARCH)) w]"
F_F = "(case [#equalsData poster (case [#unConstrData [first w]] (\\ kt (case kt #headList)))] SEARCH)"
def prog(self, first=False):
    body = f"""(let (open {OPEN} {'first ' + FIRST if first else ''}
      walk (\\ f raw [(case [#unListData raw] f) f])
      search (\\ test _ l (case l [walk (\\ h t s (case [test h] [(case t s) s] (\\ _ unit)))])))
[open [open (\\ ins txr cr (case cr (\\ red more (case more
 [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _
  (case [#dropList 6 txr] [(\\ value range [search [#equalsData poster]
    [walk [open (\\ r res (case res [open [open (\\ lock _ money _ t s
      (case [#equalsData r own] [(\\ z (case [#equalsData z lock] z)) [(case t s) s]]
       (case (case [#unConstrData red] (\\ tag fields
          (case (case tag txr [#lessThanEqualsInteger [#unIData {STARTF if first else START3}] [#unIData [#headList dl]]])
            (case fields (\\ w extra (case extra error {self.replace('SEARCH', '[search ' + TESTO + ']')})) unit))))
          lock)))]]))] ins]])
      {VAL}]"""
    return body
if __name__ == "__main__":
    out = {"r2fix-e/e1": prog(E_), "r2fix-e/e1f": prog(E_F, True), "r2fix-f/f1": prog(F_), "r2fix-f/f1f": prog(F_F, True)}
    for k, s in out.items(): (C / f"{k}.src").write_text(s)
    subprocess.run([sys.executable, H / "bal.py", *[C / f"{k}.src" for k in out]])
