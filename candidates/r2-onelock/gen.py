"""Builds every one-lock variant from a template, so only the check differs. Run from anywhere: python3 gen.py"""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent.parent / "lab"))
import cost, uplc
F01 = "f0 (\\ x (case [#unConstrData x] (\\ _ #headList))) f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
K = "(\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))"
EARLY = "[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
OUTS = "(case ins (\\ _ #tailList))"
def prog(find, own, sign, award=f"[find {K}]", refund="purpose", A="[f0 [f0 %s]]", ownval="[f1 %s]", extra=""):
    x = f"(case (case tag {OUTS} {EARLY}) (case fields {award} {refund}))"
    return f"""(\\ ctx (let ({F01} {extra} find {find} ada [#lookupCoin $ $])
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers
 (let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData {ownval % own}]]])
  (case [#equalsData {A % x} {sign}] unit))))))))))))))))"""
loop = lambda params, body: f"(\\ {params} raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t {body})])"
T = "(case [#equalsData [k h] v] %s %s)"; REC = "(case t [s s])"
CH, CZ = "[f0 [f0 [f1 h]]]", "[f0 [f0 z]]"; E = f"[#equalsData {CH} {CZ}]"
IN, SG = "(case ins [find f0 [f0 purpose] false])", "(case signers [find (\\ x x) [f0 datum] true])"
FO = "(case c [f1 h] v)"
Q = "(\\ i [f0 [f0 [f1 i]]])"; I = "(\\ x x)"
leaf3 = dict(refund="range", A="[f0 [f0 [f0 %s]]]", ownval="[f1 [f1 %s]]")
V = {}
V["base-217"] = prog(loop("k v c", T % (f"[(\\ z (case c (case {E} z) z)) {REC}]", FO)), IN, SG)
V["UNSAFE-nolock-flagged"] = prog(loop("k v c", T % (REC, FO)), IN, SG)
# no flag at all: find returns the element; leftover fields checked where the winner is opened
V["UNSAFE-nolock"] = prog(loop("k v", T % (REC, "h")), "(case ins [find f0 [f0 purpose]])", "(case signers [find (\\ x x) [f0 datum]])", award=f"(\\ win rest (case rest win [find {K} win]))", **leaf3)
V["unit-scrutinee"] = prog(loop("k v c", T % (f"[(\\ z (case (case c {E} unit) z)) {REC}]", FO)), IN, SG)
# after own: walk the inputs behind it with a second small loop
V["suffix-inline"] = prog(loop("k v c", T % (REC, f"(case c [(\\ z [(\\ g (case t [g g] z)) (\\ g h t (case {E} (case t [g g] z)))]) [f1 h]] v)")), IN, SG)
# comparator as a parameter, applied to both elements
V["both-sides-key"] = prog(loop("q k v", T % ("[(\\ z (case [#equalsData [q h] [q z]] z)) (case t [s s])]", "h")), f"(case ins [find {Q} f0 [f0 purpose]])", f"(case signers [find {I} {I} [f0 datum]])",
    award=f"(\\ win rest (case rest win [find {I} {K} win]))", **leaf3)
# mismatch handler as a function argument (case failure lives in the inputs' handler)
V["handler-arg"] = prog(loop("m k v", T % (f"[m h {REC}]", "h")), f"(case ins [find (\\ h z (case [#equalsData {CH} [f0 [f0 [f1 z]]]] z)) f0 [f0 purpose]])", f"(case signers [find (\\ _ z z) {I} [f0 datum]])",
    award=f"(\\ win rest (case rest win [find (\\ _ z z) {K} win]))", **leaf3)
# key = reference of the FIRST input with this input's credential
V["first-of-credential-key"] = prog(loop("k v c", T % (REC, "(case c h v)")), "(case ins [find (\\ i [f0 (case ins [find cred [cred i] false])]) [f0 purpose] false])", SG, ownval="[f1 [f1 %s]]", extra=f"cred {Q}")
# two passes: find own, find first with own credential, require the same reference
V["two-pass"] = prog(loop("k v c", T % (REC, "(case c h v)")), "[(\\ a (case [#equalsData [f0 a] [f0 purpose]] error a)) (case ins [find cred [cred (case ins [find f0 [f0 purpose] false])] false])]", SG, ownval="[f1 [f1 %s]]", extra=f"cred {Q}")
# project once: y is the output (inputs) or v (others); equal -> v, which poisons an input search but suits the others
V["UNSAFE-poison-v"] = prog(loop("k v c", f"[(\\ y {T % ('[(\\ z (case [#equalsData [f0 [f0 y]] [f0 [f0 z]]] z v)) ' + REC + ']', 'y')}) {FO}]"), IN, SG)
ff = lambda s: s.replace("[f0 [f0 [f1 h]]]", "[g [f1 h]]").replace("[f0 [f0 z]]", "[g z]").replace("[f0 [f0 [f0 range]]]", "[g [f0 range]]")
V["shared-f0f0"] = ff(prog(loop("k v c", T % (f"[(\\ z (case (case c {E} unit) z)) {REC}]", FO)), IN, SG, A="[g %s]", extra="g (\\ x [f0 [f0 x]])"))
if __name__ == "__main__":
    b = None
    for n, s in V.items():
        (H / f"{n}.src").write_text(s + "\n")
        try: r = cost.score(uplc.parse(s))
        except uplc.Fail: print(f"{n:26} FAILS a priced award"); continue
        b = b or r
        print(f"{n:26} {r['award']:6} ({r['award']-b['award']:+5})  {r['bytes']} bytes {r['bits']} bits ({r['bits']-b['bits']:+4})  {r['steps']:.1f} steps ({r['steps']-b['steps']:+.1f})")
