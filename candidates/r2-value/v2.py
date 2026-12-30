from v import *
V = {}
V["f0-outside-datum"] = r(B, ("(case "+PK+" datum [f0 o])", "[f0 (case "+PK+" datum o)]"))
V["eqbytes-final"] = r(B, ("[#equalsData\n     "+T, "[#equalsByteString [#unBData "+T), ("purpose))]]\n     (case signers [find (\\ x x) [f0 datum] true])]", "purpose))]]]\n     [#unBData (case signers [find (\\ x x) [f0 datum] true])]]"))
s = (H/"time-after.src").read_text()
s = r(s, (RET, "h"), (CHK, "[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 [f1 z]]]]"), ("[f1 (case ins", "[f1 [f1 (case ins"), ("false])]]]]", "false])]]]]]"), ("(T [f0 [f0 (case", "(T [f0 [f0 [f0 (case"), ("range))]])", "range))]]])"), ("[#unIData [f0 T]]", "[#unIData T]"))
V["time-after-return-h"] = s
# not equivalent, only to price what each requirement costs
V["PRICE-ONLY-no-self-award"] = r(B, ("(case [#equalsData\n     "+T, "[(\\ _ _ unit) (case (case tag"), ("purpose))]]\n", "purpose))\n"), ("true])] unit)", "true])]"))
V["PRICE-ONLY-no-funded"] = r(B, (PK, "true"))
ne = "ne (\\ a b w (case [#equalsData [f0 [f0 a]] b] w))"
V["shared-ne"] = r(B, ("find (\\ k", ne+" find (\\ k"), ("(case "+CHK+" z)", "[ne [f1 h] [f0 [f0 z]] z]"), ("(case [#equalsData\n     "+T, "[ne (case (case tag"), ("purpose))]]\n", "purpose))\n"), ("true])] unit)", "true]) unit]"))
V["shared-ne-purpose"] = r(B, ("find (\\ k", "ne (\\ h z (case "+CHK+" z)) find (\\ k"), ("(case "+CHK+" z)", "[ne h z]") if False else ("(case c (case "+CHK+" z) z)", "(case c [ne h z] z)"),
  ("(case [#equalsData\n     "+T, "[(\\ _ _ unit) [ne purpose (case (case tag"), ("purpose))]]\n", "purpose))]\n"), ("true])] unit)", "true])]"))
if __name__ == "__main__":
    sys.path.insert(0, str(R/"lab")); import cost, uplc
    for n, s in V.items():
        p = H/(n+".src"); p.write_text(s)
        o = subprocess.run([sys.executable, str(R/"lab/cost.py"), str(p)], capture_output=True, text=True)
        print(n.ljust(26), (o.stdout.strip() or o.stderr.strip().splitlines()[-1]))
    vc = r(B, (ADA, ""), ("[#lessThanEqualsInteger [ada [#unValueData [f1 "+OWN+"]]]]", "[#unValueData [f1 "+OWN+"]]"), (PK, "[#valueContains [#unValueData [f1 o]] funded]"))
    t = uplc.parse(vc); print("valueContains (NOT equivalent, size only)", uplc.bits(t), "bits", uplc.size(t), "bytes")
