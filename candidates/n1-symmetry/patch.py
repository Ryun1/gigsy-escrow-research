from pathlib import Path
p=Path(__file__).resolve().parent/'gen.py'; s=p.read_text()
a=s.index("# 9 leader check"); b=s.index("# 10 flag moved")
s=s[:a]+'''# 9 the inputs get a loop of their own, so the comparison needs no flag; signers and outputs share a plain one
EACH = "each (\\\\ f raw _ (case [#unListData raw] [f f]))"
OWNLOOP = f"(case ins [each (\\\\ s h t (case [#equalsData [f0 h] [f0 purpose]] [(\\\\ z (case {E} z)) {REC}] [f1 h]))])"
V["own-loop"] = prog(f"(\\\\ k v c [each (\\\\ s h t (case [#equalsData [k h] v] {REC} (case c v v)))])", OWNLOOP, SG, extra=EACH)
V["own-loop-field-check"] = prog(f"(\\\\ k v [each (\\\\ s h t (case [#equalsData [k h] v] {REC} v))])", OWNLOOP, f"(case signers [find {I} [f0 datum]])", award=f"(\\\\ win rest (case rest win [find {K} win]))", extra=EACH)
'''+s[b:]
s=s.replace('V["distinct-by-q"]','V["UNSAFE-distinct-by-q"]')
p.write_text(s)
