"""Based on ramosn's public entry (candidates/public/ramosn-221.src), with names. Each part can be swapped."""
import sys
from pathlib import Path
D = Path(__file__).parent; R = D.parents[1]; sys.path.insert(0, str(R / "lab"))
P = dict(
 open="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))",
 cred="[open (\\ c _ (case [#unConstrData c] (\\ t (case t #headList #listData))))]",
 E="(case [#equalsData [cred o] [cred z]] z)",
 ret="[#headList rest]",
 paid="[funded [ada [#unValueData [#headList more]]]]",
 lockv="[ada [#unValueData [open (\\ _ #headList) LOCK]]]", lock="[find open ref false ins]",
 time="(case [#unConstrData [cred range]] (\\ _ #headList))",
 K="(\\ j [open (\\ a more [j (case PAID cre a)])])", fb="range", sig="(case sg [find (\\ x x) cre true])",
 final="(case [#equalsData [cred (case (case tag [#tailList txr] [#lessThanEqualsInteger [#unIData TIME] [#unIData [#headList dl]]]) (case fields [find KK] FB))] SIG] unit)",
 fund="(let (funded [#lessThanEqualsInteger LOCKV]) FINAL)",
 lov1="", lov2="ada [#lookupCoin $ $]",
 rng="(case [#dropList 6 txr] (\\ range sg FUND))",
 find="(\\ k v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [k (\\ key rest (case [#equalsData key v] (case rest (case c (\\ o _ t [(\\ z EE) (case t [s s])]) [s s])) (\\ _ (case c RET v))))])])")
def make(name, **kw):
    p = {**P, **kw}
    s = f"""(let (open {p['open']}) (let (cred {p['cred']} find FIND {p['lov1']})
 [open [open (\\ ins txr crest (let ({p['lov2']}) (case crest (\\ red more (case more [open (\\ ref dopt (case dopt [open [open (\\ cre dl _ _ _
  (case [#unConstrData red] (\\ tag fields RNG)))]]))])))))]]))"""
    for a, b in (("FIND", p["find"]), ("EE", p["E"]), ("RET", p["ret"]), ("RNG", p["rng"]), ("FUND", p["fund"]), ("FINAL", p["final"]), ("LOCKV", p["lockv"]), ("LOCK", p["lock"]),
                 ("TIME", p["time"]), ("KK", p["K"]), ("PAID", p["paid"]), ("FB", p["fb"]), ("SIG", p["sig"])): s = s.replace(a, b)
    s = s.replace("(let () ", "(let () "); (D / f"{name}.src").write_text(s + "\n"); return s
LV = "lov (\\ l [#lookupCoin $ $ [#unValueData [#headList l]]])"
lv = dict(paid="[funded [lov more]]", lockv="[open (\\ _ lov) LOCK]")
if __name__ == "__main__":
    make("r0-ramosn")
    make("r1-lov", lov2=LV, **lv)
    make("r2-lov-first", lov2="", lov1=LV, **lv)
