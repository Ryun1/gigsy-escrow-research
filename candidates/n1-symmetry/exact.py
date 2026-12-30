"""One-lock ideas applied to the best EXACT contract (n1-object/v12-exact-lov-first)."""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1] / "lab"))
import cost, uplc
B = (H.parent / "n1-object/v12-exact-lov-first.src").read_text()
def sub(s, *ps):
    for a, b in ps: assert a in s, a; s = s.replace(a, b)
    return s
EQ = "[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]]"; T2 = f"(case c (case {EQ} z) z)"
TAIL = "\n     [#constrData zero [#mkCons (case signers [find (\\ x x) [f0 datum] true]) nil]]] unit)"
V = {"exact-base": B, "exact-scrutinee": sub(B, (T2, f"(case (case c {EQ} unit) z)"))}
G = lambda s: sub(s, (" lov (", " g (\\ x [f0 [f0 x]]) lov ("), ("[f0 [f0 [f1 h]]]", "[g [f1 h]]"), ("[f0 [f0 z]]", "[g z]"), ("[f0 [f0 [f0 range]]]", "[g [f0 range]]"))
V["exact-g"] = G(V["exact-scrutinee"])
# one 'credential of address a must differ from b, then w' for self-award and one-lock
V["exact-ne-address"] = sub(B, (" find (\\ k", " ne (\\ a b w (case [#equalsData [f0 a] b] w)) find (\\ k"), (T2, "(case c [ne [f0 [f1 h]] [f0 [f0 z]] z] z)"),
    ("(case [#equalsData\n     [f0 (case (case tag", "[ne (case (case tag"), ("purpose))]" + TAIL, "purpose))" + TAIL[:-7] + " unit]"))
V["exact-ne-address"] = V["exact-ne-address"].replace(" nil]]] unit]", " nil]] unit]")
# same, at output depth: the output search returns the output itself (marker `red` is never equal to the winner inside it)
V["exact-ne-output"] = sub(V["exact-ne-address"], ("[f0 a] b] w", "[f0 [f0 a]] b] w"), ("[ne [f0 [f1 h]]", "[ne [f1 h]"), ("(case c [f1 h] v)", "(case c [f1 h] h)"))
for n, s in V.items():
    (H / f"{n}.src").write_text(s)
    try: r = cost.score(uplc.parse(s)); print(f"{n:22} {r['award']} {r['bytes']}B {r['bits']} {r['steps']:.0f}")
    except uplc.Fail: print(n, "FAILS a priced award")
