"""Writes the variants of this folder and prints bits, run, price and both paths."""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / "fractions"))
import price as P
ctx = P.scored("escrow"); B = (H.parent / "e-pairs/d6b.src").read_text().strip(); L = (H.parents[1] / "escrow/best-10174.src").read_text().strip()
def r(s, *ps):
    for a, b in ps: assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    return s
W = "(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
i = B.index("(\\ w ex [#equalsData ") + len("(\\ w ex [#equalsData "); KEY = B[i:B.index("]) [#lessThanEqualsInteger ")]
START = "[#unIData (case [#unConstrData bnd] (\\ _ #headList))]"; RR = "(case g [W [#equalsData cre]])"
i = B.index("(case [(case fs (\\ w ex"); end = B[i:B.index(" unit)") + 6]
VAL = "[O (\\ _ #headList) [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
V = {
 "w-tied-once": lambda: r(B, (W, "[(\\ p [p p]) (\\ s test raw (case [#unListData raw] (\\ h t (case [test h] [s s test [#listData t]] #headList))))]")),
 "w-self": lambda: r(B, (W, "(\\ w test raw (case [#unListData raw] (\\ h t (case [test h] [w w test [#listData t]] #headList))))"), ("[W [#equalsData [#con", "[W W [#equalsData [#con"), ("[W [O (\\ r res", "[W W [O (\\ r res"), ("[W [#equalsData cre]]", "[W W [#equalsData cre]]")),
 "let-by-constr": lambda: r(B, ("(let (W", "(letc (W")),
 "UNSAFE-list-picks": lambda: r(B, (end, f"(case (case [(case tag #unMapData (\\ _ dl)) {RR}] (case fs (\\ w ex _ t [#equalsData {KEY} (case t error cre)]) (\\ d _ [#lessThanEqualsInteger {START} [#unIData d]]))) unit)")),
 "UNSAFE-list-picks-null": lambda: r(B, (end, f"(case (case [(case tag #unMapData (\\ _ dl)) {RR}] (case fs (\\ w ex _ (case [#equalsData cre {KEY}] #nullList)) (\\ d _ [#lessThanInteger [#unIData d] {START}]))) error unit)")),
 "map-late": lambda: r(B, (f"[(case tag #tailList (\\ _ dl)) [#unMapData {RR}]]", f"[(case tag (\\ m [#tailList [#unMapData m]]) (\\ _ dl)) {RR}]")),
 "hit-reads-deadline": lambda: r(B, (end, f"(case [(case fs (\\ w ex r (case [#equalsData cre {KEY}] [#tailList [#unMapData r]])) (\\ d [#lessThanInteger [#unIData d] {START}])) (case g (\\ s r [W [#equalsData cre] s (case tag r dl)]))] error unit)")),
 "value-by-tail": lambda: r(B, (VAL, "[#headList (case [#unConstrData " + VAL[len("[O (\\ _ #headList) "):-1] + "] (\\ _ #tailList))]")),
 "headlist-named": lambda: r(B.replace("#headList", "Q"), ("(let (W", "(let (Q #headList W")),
 "key-as-bytes": lambda: r(B, (KEY, "[#unBData " + KEY + "]"), ("(\\ w ex [#equalsData ", "(\\ w ex [#equalsByteString "), ("[#unIData d]) cre)", "[#unIData d]) [#unBData cre])")),
}
def split(s): return [round(P.price(s, [c])[1], 1) for c in ctx]
if __name__ == "__main__":
    b0 = P.price(B, ctx)
    for k, s in {"d6b": lambda: B, "live": lambda: L, **V}.items():
        try: s = s(); p = P.price(s, ctx)
        except Exception as e: print(k, "ERR", repr(e)[:200]); continue
        if k not in ("d6b", "live"): (H / f"{k}.src").write_text(s + "\n")
        print(f"{k:20}", p and f"{p[2]:10.2f} {p[0]} bits ({p[0]-b0[0]:+}) run {p[1]:.1f} ({p[1]-b0[1]:+.1f}) {split(s)}")
