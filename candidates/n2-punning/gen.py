"""Q28 variants. Each is the 13,135 exact file with named parts swapped. python gen.py writes the .src files."""
from pathlib import Path
D = Path(__file__).parent
E = "[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]]"
OUT = "(case ins (\\ _ #tailList))"
LTE = "[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
LTX = "[#lessThanEqualsInteger [#unIData [f0 x]] [#unIData [f1 datum]]]"
PAID = "[funded [ada [#unValueData [f1 o]]]]"
def build(name, final, eq="[#equalsData [k h] v]", hit="(case c [f1 h] v)", params="k v c raw _", e=E, pre="", lock="(case ins [find f0 [f0 purpose] false])",
          datum="[f0 [f1 purpose]]", lets="", open_red=("(case [#unConstrData red] (\\ tag fields ", "))"), lv="f1"):
    o, c = open_red
    s = f"""(\\ ctx (let (f0 (\\ x (case [#unConstrData x] (\\ _ #headList))) f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))]) {pre}
 find (\\ {params} [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case {eq} [(\\ z (case (case c {e} unit) z)) (case t [s s])] {hit}))]))
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (let (ada [#lookupCoin $ $]) (case more (\\ purpose nil
 {o}(case [#unConstrData tx] (\\ z ins (case [#dropList 7 ins] (\\ range signers
 (let (datum {datum} {lets} funded [#lessThanEqualsInteger [ada [#unValueData [{lv} {lock}]]]])
  {final}))))){c})))))))))"""
    s = s.replace("(let (datum unit  funded", "(let (funded")
    (D / f"{name}.src").write_text(s + "\n")
K = f"(\\ o (case {PAID} red [f0 o]))"
SIG = "(case signers [find (\\ x x) [f0 datum] true])"
C = f"[#constrData z [#mkCons {SIG} nil]]"
def fin(k=K, c=C, r="purpose"): return f"(case [#equalsData [f0 (case (case tag {OUT} {LTE}) (case fields [find {k}] {r}))] {c}] unit)"
build("base", fin())
# marker and fallback puns: an underpaid output offers its value where an address is expected; range stands in for the purpose
build("p1-value-as-address", fin(f"(\\ o [(case {PAID} f1 f0) o])", r="range"))
# b: purpose, redeemer and datum are all "thing whose first field is searched for"; signer search hands back the datum
VF = dict(eq="[#equalsData [k h] [f0 v]]", lock="(case ins [find f0 purpose false])", datum="(case signers [find (\\ x x) [f0 [f1 purpose]] true])")
CD = "[#constrData z [#mkCons [f0 datum] nil]]"
build("p2-first-field", f"(case [#equalsData [f0 [f0 (case (case tag {OUT} {LTE}) (case fields (\\ _ [find {K} red]) purpose))]] {CD}] unit)", **VF)
# a+b: redeemer and range both opened by the same f0 f0; hole (tag 0, no field) closed inside the credential
P = "k v raw _ c"
VG = dict(VF, params=P, lock="[(case ins [find f0 purpose]) false]", datum="[(case signers [find (\\ x x) [f0 [f1 purpose]]]) true]")
S = lambda r="range": f"[f0 [f0 (case fields (\\ _ (case {OUT} [find {K} red])) {r})]]"
build("p3-redeemer-as-range", f"(case [(case tag [#equalsData [#constrData z (case fields (\\ _ [#mkCons [f0 datum]]))]] (\\ x {LTX})) {S()}] unit)", **VG)
# output as range: whole output returned
PH = "k raw _ v c"
hs = dict(params=PH, hit="(case c [f1 h] h)", lock="[(case ins [find f0]) [f0 purpose] false]")
SIGH = "[(case signers [find (\\ x x)]) [f0 datum] true]"
SO = lambda r: f"[f0 [f0 (case fields (case {OUT} [find {K}]) {r})]]"
CH = f"[#constrData z [#mkCons {SIGH} nil]]"
for n, r in (("UNSAFE-p4-output-as-range-hole", "range"), ("p4-output-as-range", "(case tag error range)")):
    build(n, f"(case [(case tag #equalsData (\\ _ x {LTX})) {CH} {SO(r)}] unit)", **hs)
build("p5-output-as-range-key", f"(let (key {SIGH}) (case [(case tag [#equalsData [#constrData z (case fields (\\ _ [#mkCons key]))]] (\\ x {LTX})) {SO('range')}] unit))", **hs)
# redeemer as credential: both are Constr 0 [x]
W = dict(lets="wrap (\\ x [#constrData z [#mkCons x nil]])")
KW = f"(\\ o [wrap (case {PAID} red [f0 o])])"
build("p6-redeemer-as-credential", f"(case [#equalsData [f0 [f0 (case tag (case {OUT} [find {KW} red true]) (case {LTE} (case fields error purpose)))]] [wrap {SIG}]] unit)", **W)
# refund redeemer as the closed flag of the lower bound: both are Constr 1 []
build("p7-refund-as-closed-flag", f"(case [#equalsData [f0 [f0 (case [#equalsData red [f1 [f0 range]]] (case {OUT} [find {KW} red true]) (case {LTE} purpose))]] [wrap {SIG}]] unit)", open_red=("", ""), **W)
# purpose as input: f0 f0 f1 is the poster's key on the purpose and the credential on an input
build("p8-purpose-as-input", fin(c=f"[#constrData z [#mkCons (case signers [find (\\ x x) [g purpose] true]) nil]]").replace("[f1 datum]", "[f1 [f0 [f1 purpose]]]"),
      pre="g (\\ x [f0 [f0 [f1 x]]])", e="[#equalsData [g h] [g z]]", hit="(case c h v)", lv="f1", lock="[f1 (case ins [find f0 [f0 purpose] false])]", datum="unit")
# hash-only: the one-lock comparison run on (purpose, winner)
build("p9-lock-check-as-self-award", f"(case [same purpose (case (case tag {OUT} {LTE}) (case fields [find {K}] range))] [(\\ _ unit) {SIG}])",
      pre="same (\\ h z [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]])", e="[same h z]")
