"""Diagnosis only (uses the answer, so it is not a planted test): p3 with the ending already right, the two branches still to refill."""
import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent)); from mark import *
s=(H/"p3m.src").read_text(); s=rep(s,("[1001 (case [2000 (case [#unMapData","(case [[1009 (case [#unMapData"),(")))))] error unit)]",")))))] range] error unit)")) if ")))))] error unit)]" in s else None
assert s; s=s.replace("[1002 ","[1001 ").replace("[1003 ","[1002 ").replace("[[1009 (case","[(case")
s=s.replace(")))))] range] error unit)","))))) range] error unit)")
(H/"diag.src").write_text(s); (H/"diag.tok").write_text(" ".join(tok.tok(uplc.parse(s)))+"\n"); print("ok")
